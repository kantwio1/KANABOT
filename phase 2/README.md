Project Title: KANNABOT
Name: Kweku Antwi-Obeng
B#: B00869372
Premise:
    Hybrid-decision support system
    Structured Database of strains, cannabinoids, and terpenes
    Recommendation pipeline with multiple stages
Layers:
    Rules
    Retrieval
Boundary:
    Educational 
    Clinically-Reviewed
    Can not recommend dosing
What it is:
    User Input(s):
        Personal preferences
        Consumption Method 
        Effects
        Desired / Undesired 
        Duration
        Onset Time 
        Experience Level
        Context(Optional)
            Medical
            Recreational
            General Education Only
    System Dependencies:
        Strain Database
        20 to 200(to start)
        Fields:
            Name
            Strain Type
            Sativa
            Indica
            Hybrid 
            Cannabinoid-level
            THC
            CBD
            Any other applicable cannabinoids 
            Dominant Terpenes
            Search the internet for most prevalent terpenes
            Effect Tags
            Onset Time
    Categories:
        Duration 
        Onset
        Source 
        Recommendation Engine
        Rules
        Filter Matches
    Based on inputs
    Ranking sub-system
    Weighted Score Sum 
    Categories(Scale of 0-10):
        Goal
        Onset
        Duration 
        Experience
        Method 
        Undesirable Effects
        System Outputs
        Top 5 recommended strains
Education/Explanation Module
Consumption Methods 
Onset Time
Duration
Intensity
Dose Control Ease
Known cautions
General safety tips / tricks 
Implementation:
Frontend
CLI/Terminal
Provide options based on database and have the user input a number depending on how many are currently available  
Backend
POST /profile
accept user preferences
GET/methods/recommendation
return recommended consumption methods
POST/ recommend 
return ranked products
GET/ product/{id}
return information for Top 5  
GET/ education/methods
Database
Strain Table
id
name
thc
cbd
terp1 
terp2
terp3
effect 1 & score
effect 2 & score
effect 3 & score
usrlvl
srce
Consumption Method
mthd
onset
dosecntrl
info
Feedback
id
strainid
hlpful
notes
Logical Flow
User interacts w/CLI 
Backend guardrail check
Return 1 or 2 best-fit consumption methods w/explanation as to why
Strain Filtration
Return top 5 strains w/explanation as to why
Display recommended strains/consumption methods, educational notes, and safety tips
