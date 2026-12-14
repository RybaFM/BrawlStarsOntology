# BrawlStarsOntology

## Prefixes:
* bs: = http://fmfi.uniba.sk/brawlstars# (our classes, properties, and individuals)
* rdfs: = built-in RDF labels (rdfs:label = Name, rdfs:comment = Description)
* xsd: = data types (xsd:string, xsd:integer, xsd:float)

# Brawler

## bs:Brawler
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasBrawlerClass : bs:BrawlerClass
* bs:hasRarity : bs:BrawlerRarity
* bs:health : xsd:integer
* bs:movementSpeed : xsd:string
* bs:hasAbility : bs:Ability

## bs:BrawlerRarity (individuals)
1) bs:StartingBrawler
2) bs:Rare
3) bs:SuperRare
4) bs:Epic
5) bs:Mythic
6) bs:Legendary
7) bs:Ultra

## bs:BrawlerClass (individuals)
1) bs:Tank
2) bs:Assassin
3) bs:Support
4) bs:Controller
5) bs:DamageDealer
6) bs:Marksman
7) bs:Artillery

## bs:Effect
* bs:damage : xsd:integer
* bs:healingReduction : xsd:float
* bs:healingFromDamage : xsd:float
* bs:stunDuration : xsd:float

... fill out later, probably effect will be parent-class for subclasses of 
specific effects, not class containing attributes

## bs:Ability
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasEffect : bs:Effect

Subclasses:
1) bs:Attack
2) bs:Super
3) bs:Gadget
4) bs:StarPower
5) bs:Hypercharge

### bs:Attack (subclass of bs:Ability)
* bs:range : xsd:string
* bs:reloadSpeed : xsd:string

### bs:Super (subclass of bs:Ability)
* bs:range : xsd:string

### bs:Gadget (subclass of bs:Ability)
* bs:cooldown : xsd:integer

### bs:StarPower (subclass of bs:Ability)

### bs:Hypercharge (subclass of bs:Ability)

## bs:Buffie (subclass of bs:Ability)

Subclasses:
1) bs:GadgetBuffie
2) bs:StarBuffie
3) bs:HyperBuffie

### bs:GadgetBuffie (subclass of bs:Buffie)

### bs:StarBuffie (subclass of bs:Buffie)

### bs:HyperBuffie (subclass of bs:Buffie)

# Event

## bs:Event
* rdfs:label : xsd:string
* bs:hasGameMode : bs:GameMode

## bs:GameMode
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasObjective : bs:Objective
* bs:teamSize : xsd:integer
* bs:numberOfTeams : xsd:integer

## bs:Objective (individuals)
1) bs:GemCollection
2) bs:GoalScoring
3) bs:Elimination
4) bs:Occupation

... fill out later
