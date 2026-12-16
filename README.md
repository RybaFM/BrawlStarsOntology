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
* bs:effectAmount : xsd:integer
* bs:effectPercentage : xsd:float
* bs:effectDuration : xsd:float

Subclasses:
1) bs:DamageEffect
2) bs:HealingEffect
3) bs:ControlEffect
4) bs:BuffEffect
5) bs:DebuffEffect
6) bs:UtilityEffect
7) bs:MovementEffect

Subsubclasses:
1) bs:StunEffect rdfs:subClassOf bs:ControlEffect 
2) bs:SlowEffect rdfs:subClassOf bs:ControlEffect
3) bs:KnockbackEffect rdfs:subClassOf bs:ControlEffect 
4) bs:HealingReductionEffect rdfs:subClassOf bs:DebuffEffect 
5) bs:LifestealEffect rdfs:subClassOf bs:HealingEffect 
6) bs:ShieldEffect rdfs:subClassOf bs:BuffEffect 
7) bs:SuperLoadEffect rdfs:subClassOf bs:BuffEffect `# For example Buzz's circle `
7) bs:AccelerateEffect rdfs:subClassOf bs:MovementEffect
8) bs:WallBreakEffect rdfs:subClassOf bs:UtilityEffect 
9) bs:WaterWalkEffect rdfs:subClassOf bs:MovementEffect
10) bs:ObstaclePassingEffect rdfs:subClassOf bs:MovementEffect `# For example Shade's super`
11) bs:LungeEffect rdfs:subClassOf bs:MovementEffect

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
6) bs:Buffie
7) bs:SpecialAbility

### bs:Attack (subclass of bs:Ability)
* bs:range : xsd:string
* bs:reloadSpeed : xsd:string

### bs:Super (subclass of bs:Ability)
* bs:range : xsd:string

### bs:Gadget (subclass of bs:Ability)
* bs:cooldown : xsd:integer

### bs:StarPower (subclass of bs:Ability)

### bs:Hypercharge (subclass of bs:Ability)

### bs:Buffie (subclass of bs:Ability)

Subclasses:
1) bs:GadgetBuffie
2) bs:StarBuffie
3) bs:HyperBuffie

#### bs:GadgetBuffie (subclass of bs:Buffie)

#### bs:StarBuffie (subclass of bs:Buffie)

#### bs:HyperBuffie (subclass of bs:Buffie)

### bs:SpecialAbility (subclass of bs:Ability)

# GameModes

## bs:GameMode
* rdfs:label : xsd:string
* rdfs:comment : xsd:string
* bs:hasObjective : bs:Objective
* bs:hasGameModeFamily : bs:GameModeFamily
* bs:teamSize : xsd:integer
* bs:numberOfTeams : xsd:integer

## bs:GameModeFamily (individuals)
1) bs:ShowdownMode
2) bs:GemGrabMode
3) bs:BrawlBallMode
4) bs:HeistMode
5) bs:KnockoutMode
6) bs:BrawlHockeyMode
7) bs:DuelsMode
8) bs:BasketBrawlMode
9) bs:BrawlArenaMode

## bs:EventGameModeFamily (subclass of GameModeFamily, individuals)
1) bs:RoboRumbleMode
2) bs:BossFightMode

## bs:Objective (individuals)
1) bs:GemCollection
2) bs:GoalScoring
3) bs:Elimination
4) bs:Occupation

... fill out later
