import csv
from rdflib import BNode, Graph, Literal, Namespace
from rdflib.collection import Collection
from rdflib.namespace import OWL, RDF, RDFS, XSD

BS = Namespace("http://fmfi.uniba.sk/brawlstars#")
class AboxBuilder:
    def __init__(self):
        self.graph = Graph()
        self.graph.bind("bs", BS)
        self.graph.bind("owl", OWL)

        self.brawlers = []
        self.abilities = []


    def read_csv(self, file_name):
        path = f"{file_name}"
        with open(path, encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def add(self, subject, predicate, value):
        #Triple
        self.graph.add((subject, predicate, value))

    def add_individual(self, iri, rdf_class, label="", comment=""):
        self.add(iri, RDF.type, OWL.NamedIndividual)
        self.add(iri, RDF.type, rdf_class)
        if label:
            self.add(iri, RDFS.label, Literal(label, datatype=XSD.string))
        if comment:
            self.add(iri, RDFS.comment, Literal(comment, datatype=XSD.string))

    def add_string(self, subject, predicate, value):
        if value:
            self.add(subject, predicate, Literal(value, datatype=XSD.string))

    def add_integer(self, subject, predicate, value):
        if value:
            self.add(subject, predicate, Literal(int(value), datatype=XSD.integer))

    def add_float(self, subject, predicate, value):
        if value:
            self.add(subject, predicate, Literal(float(value), datatype=XSD.float))


    def add_brawlers(self):
        for row in self.read_csv("data/brawlers.csv"):
            brawler = BS[row["id"]]
            self.brawlers.append(brawler)
            self.add_individual(brawler, BS.Brawler, row["label"], row["comment"])
            self.add(brawler, BS.hasBrawlerClass, BS[row["brawlerClass"]])
            self.add(brawler, BS.hasRarity, BS[row["rarity"]])
            self.add_integer(brawler, BS.health, row["health"])
            self.add_string(brawler, BS.movementSpeed, row["movementSpeed"])

    def add_abilities(self):
        for row in self.read_csv("data/abilities.csv"):
            ability = BS[row["id"]]
            self.abilities.append(ability)

            self.add_individual(ability, BS[row["type"]], row["label"], row["comment"])
            self.add(BS[row["brawler"]], BS.hasAbility, ability)

            self.add_string(ability, BS.range, row["range"])
            self.add_string(ability, BS.reloadSpeed, row["reloadSpeed"])
            self.add_integer(ability, BS.cooldown, row["cooldown"])

    def add_gears(self):
        for row in self.read_csv("data/gears.csv"):
            gear = BS[row["id"]]
            self.abilities.append(gear)
            self.add_individual(gear, BS[row["type"]], row["label"], row["comment"])

            if row["brawlers"] == "All":
                owners = self.brawlers
            else:
                owners = [BS[name] for name in row["brawlers"].split()]
            for brawler in owners:
                self.add(brawler, BS.hasAbility, gear)

    def add_effects(self):
        for row in self.read_csv("data/effects.csv"):
            effect = BNode()
            self.add(BS[row["ability"]], BS.hasEffect, effect)
            self.add(effect, RDF.type, BS[row["type"]])

            self.add_integer(effect, BS.effectAmount, row["effectAmount"])
            self.add_float(effect, BS.effectPercentage, row["effectPercentage"])
            self.add_float(effect, BS.effectDuration, row["effectDuration"])

    def add_all_different(self, individuals):
        node = BNode()
        members = BNode()
        self.add(node, RDF.type, OWL.AllDifferent)
        Collection(self.graph, members, individuals)
        self.add(node, OWL.distinctMembers, members)

    def build(self):
        self.add_brawlers()
        self.add_abilities()
        self.add_gears()
        self.add_effects()
        self.add_all_different(self.brawlers)
        self.add_all_different(self.abilities)

    def save(self, file_name="abox.ttl"):
        self.graph.serialize(file_name, format="turtle")
        print(f"{file_name} written, {len(self.graph)} triples")


if __name__ == "__main__":
    builder = AboxBuilder()
    builder.build()
    builder.save()
