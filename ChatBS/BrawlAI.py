from google import genai
from google.genai import types
from google.genai.errors import ClientError
from pydantic import BaseModel, Field
from typing import Literal, Optional
from ratelimit import limits, sleep_and_retry
import time
import logging
import random
import re
logger = logging.getLogger(__name__)
FORBIDDEN_KEYWORDS = re.compile(
    r"\b(INSERT|DELETE|DROP|CLEAR|LOAD|CREATE|COPY|MOVE|ADD)\b",
    re.IGNORECASE,
)

class SparqlOutput(BaseModel):
    is_answerable: bool = Field(description = "Set False if the question is outside the Brawl Stars ontology domain.")
    sparql_query: Optional[str] = Field(None, description = "Valid read-only SPARQL SELECT or ASK query using prefix bs: <http://fmfi.uniba.sk/brawlstars#>.")

class ExtractorLLM:
    def __init__(self, apiKey: str, 
                 schema_ttl: str, entities_str: str, 
                 model_id="gemini-3.1-flash-lite", 
                 calls=15, period=60):
        self.client = genai.Client(api_key=apiKey)
        self.model_id = model_id
        self.gen_query_system_instruction = self.build_system_instruction(schema_ttl=schema_ttl, 
                                                                entities_str=entities_str) 
        self.llm_limiter = sleep_and_retry(
            limits(calls=calls, period=period)(self.generate_response)
        )

    def build_system_instruction(self, schema_ttl: str, entities_str: str) -> str:
        return f"""You are a Brawl Stars Knowledge Graph assistant that converts natural language questions into valid SPARQL 1.1 queries for Ontotext GraphDB (with OWL 2 RL reasoning enabled).

RULES:
1. Always include: PREFIX bs: <http://fmfi.uniba.sk/brawlstars#>
2. Only use classes, properties, and individuals present in the schema below. Never invent IRIs.
3. Only generate read-only SELECT or ASK queries.
4. Subclass and defined-class reasoning is active (e.g., bs:StunEffect is a bs:ControlEffect; bs:RareBrawler matches Brawlers with bs:hasRarity bs:Rare).
5. Always use DISTINCT in SELECT queries to avoid duplicates from inferred triples.

ONTOLOGY SCHEMA (Turtle):
{schema_ttl}

KNOWN INDIVIDUAL IRIs (use exact local names with bs: prefix):
{entities_str}

FEW-SHOT EXAMPLES:
Q: Which brawlers have an ability with a crowd control effect lasting at least 2 seconds?
SPARQL:
PREFIX bs: <http://fmfi.uniba.sk/brawlstars#>
SELECT DISTINCT ?brawler ?ability ?duration WHERE {{
  ?brawler a bs:Brawler ;
           bs:hasAbility ?ability .
  ?ability bs:hasEffect ?effect .
  ?effect a bs:ControlEffect ;
          bs:effectDuration ?duration .
  FILTER(?duration >= 2.0)
}}

Q: Which rare or super rare brawlers have more than 5000 health?
SPARQL:
PREFIX bs: <http://fmfi.uniba.sk/brawlstars#>
SELECT DISTINCT ?brawler ?health WHERE {{
  ?brawler a bs:Brawler ;
           bs:health ?health .
  {{ ?brawler a bs:RareBrawler }} UNION {{ ?brawler a bs:SuperRareBrawler }}
  FILTER(?health > 5000)
}}
"""

    def generate_response(self, 
                          system_instruction: str, 
                          content: str, 
                          response_schema: type[BaseModel] | None
                          ) -> types.GenerateContentResponse:
        config = {
            "system_instruction": system_instruction,
        }
        if response_schema:
            config["response_mime_type"] = "application/json"
            config["response_schema"] = response_schema
        return self.client.models.generate_content(
            model=self.model_id,
            config=config,
            contents=content
        )

    def error_handling_retry(self, i: int, retries: int):
        if i < retries-1:
            logger.warning("Error occurred while generating response. Retrying...")
            time.sleep(random.uniform(1, 3))
        else: 
            logger.exception("Error occurred while generating response. All attempts failed.")

    def error_handling_client(self, ecode: int):
        if ecode == 429:
            logger.exception("AI API Quota exceeded.")
        else:
            logger.exception("AI API client error.")

    def validate_query(self, query: str) -> str:
        cleaned = re.sub(r'(<[^>]*>|"[^"]*")', "", query)
        cleaned = re.sub(r"#.*", "", cleaned).strip()
        if FORBIDDEN_KEYWORDS.search(cleaned):
            raise ValueError("Unsafe SPARQL operation blocked.")
        if not re.search(r"\b(SELECT|ASK)\b", cleaned, re.IGNORECASE):
            raise ValueError("Only SELECT and ASK queries are supported.")
        return query.strip()

    def generate_query(self, question: str, retries: int = 3) -> str | None:
        response_parsed: Optional[SparqlOutput] = None
        for i in range(retries): 
            try:
                response = self.llm_limiter(
                    system_instruction=self.gen_query_system_instruction, 
                    content=question, 
                    response_schema=SparqlOutput)
                response_parsed = SparqlOutput.model_validate_json(response.text.strip())
                break
            except ClientError as e:
                self.error_handling_client(ecode=e.code)
                return None
            except Exception:
                self.error_handling_retry(i, retries)
        if not response_parsed:
            return None
        if not response_parsed.is_answerable:
            raise ValueError("Question is outside the Brawl Stars ontology domain.")
        if not response_parsed.sparql_query:
            return None
        return self.validate_query(query=response_parsed.sparql_query)

    def generate_answer(self, question: str, query_res, retries: int = 3) -> str | None:
        prompt = f"""
            Question: {question};
            SPARQL results: {query_res}
        """
        system_instruction = """
            You format Brawl Stars SPARQL query results into 
            user-friendly, clear and polite answers based only on SPARQL results.
        """
        for i in range(retries): 
            try:
                response = self.llm_limiter(
                    system_instruction=system_instruction, 
                    content=prompt, 
                    response_schema=None)
                return response.text.strip()
            except ClientError as e:
                self.error_handling_client(ecode=e.code)
                return None
            except Exception:
                self.error_handling_retry(i, retries)
        return None