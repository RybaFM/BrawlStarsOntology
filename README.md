# BrawlStarsOntology

## Prefixes:
* bs: = http://fmfi.uniba.sk/brawlstars# (our classes, properties, and individuals)
* rdfs: = built-in RDF labels (rdfs:label = Name, rdfs:comment = Description)
* xsd: = data types (xsd:string, xsd:integer, xsd:float)

# Brawler

## bs:Brawler
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasClass : bs:BrawlerClass
* bs:hasRarity : bs:BrawlerRarity
* bs:health : xsd:integer
* bs:movementSpeed : xsd:string
* bs:hasAbility : bs:Ability
* bs:hasBuffie : bs:Buffie
* bs:recommendedFor : bs:GameMode

## bs:BrawlerRarity (individuals)
1) bs:StartingBrawler
2) bs:Rare
3) bs:SuperRare
4) bs:Epic
5) bs:Mythic
6) bs:Legendary
7) bs:Ultra

## bs:BrawlerClass (individuals)
1) bs:Tanks
2) bs:Assasins
3) bs:Support
4) bs:Controllers
5) bs:DamageDealers
6) bs:Marksmen
7) bs:Artillery

## bs:Effect
* bs:damage : xsd:integer
* bs:healingReduction : xsd:float
* bs:healingFromDamage : xsd:float
* bs:stunDuration : xsd:float

... fill out later

## bs:Ability
* rdfs:label : xsd:string
* rdfs:comment : xsd:string

Subclasses:
1) bs:Attack
2) bs:Super
3) bs:Gadget
4) bs:StarPower
5) bs:Hypercharge

### bs:Attack (subclass of bs:Ability)
* bs:hasEffect : bs:Effect
* bs:range : xsd:string
* bs:reloadSpeed : xsd:string

### bs:Super (subclass of bs:Ability)
* bs:hasEffect : bs:Effect
* bs:range : xsd:string

### bs:Gadget (subclass of bs:Ability)
* bs:cooldown : xsd:integer

### bs:StarPower (subclass of bs:Ability)

### bs:Hypercharge (subclass of bs:Ability)
* bs:superBuff : xsd:string
* bs:speedBuff : xsd:float
* bs:damageBuff : xsd:float
* bs:shieldBuff : xsd:float

## bs:Buffie
* rdfs:comment : xsd:string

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
