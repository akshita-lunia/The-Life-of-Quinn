### One Life, Many Choices ###
image bg room= "bedroom.jpg"
define q = Character("Quinn")
image Quinn normal= "quinn.png"
# High School Life - Multi-Branch Version
image Quinn happy = "happy_quinn.png"
label start:
    scene bg room
    show Quinn happy at left
    "Welcome to 'One Life, Many Choices.'"
    "It's your senior year of high school, and the pressure is real."
    "You only get one shot — each choice locks out the others forever."
    "Choose carefully."
    q "Three doors…. Only one choice… what will I choose, only fate knows "
    hide Quinn happy
    show Quinn normal at left
    play music "music 1 1.mp3"
    q " I have my fair share of unpleasant party experiences, but man would I love to go back to those days. It brings back an unexplainable thrill"
    #queue music ["music 1 2.mp3","music 2 1.mp3","music 2 2.mp3","music 3 1.mp3","music 3 2.mp3","All music.mp3","music.mp3"]
    play music "music 1 2.mp3"
    q "I think these doors are cursed.. Oh well, let’s see what the other doors have to offer "
    play music "music 2 1.mp3"
    q "My grades have been tanking lately…"
    play music "music 2 2.mp3"
    q "Who keeps talking to me?  Am I being stalked?"
    stop music
    q "Ugh. This is annoying me. It's not like my grades are atrocious and I want to be able to find a middle ground "
    play music "music 3 1.mp3"
    q "OH MY GOD."
    play music "music 3 2.mp3"
    q "You’re a TALKING DOOR"
    play music "All music.mp3"
    q " Great… Then can you help me choose?"
    play music "music.mp3"
    stop music
    "Now choose you path, young one..."
    menu:
        "How will you spend your senior year?"
        "Focus on academics and secure your future.":
            $ path = "academics"
            $ _game_menu_screen = None
            $ renpy.block_rollback()
            jump academics_path
        "Go all-in on parties and skip class.":
            $ path = "party"
            $ _game_menu_screen = None
            $ renpy.block_rollback()
            jump party_path
        "Drop out and leave school behind completely.":
            $ path = "dropout"
            $ _game_menu_screen = None
            $ renpy.block_rollback()
            jump dropout_path

# ---------- ACADEMICS PATH ----------
label academics_path:
    hide Quinn normal
    show Quinn happy at left
    "You dedicate yourself to your studies, staying up late every night."
    "Your friends invite you to hang out, but you keep saying no."

    menu:
        "What do you focus on most?"
        "AP classes & college applications":
            jump academics_college
        "Science fair and competitions":
            jump academics_competition

label academics_college:
    image bg grad = "graduation.jpg"
    scene bg grad
    play music "<from 180>graduation_music.mp3"
    hide Quinn normal
    show Quinn happy at left
    "You send out college applications and anxiously wait for responses."
    "Months later, you open an acceptance letter to your dream school!"
    jump ending

label academics_competition:
    image bg fair = "science_fair.jpg"
    scene bg fair
    play music "<from 9>science_music.mp3"
    hide Quinn normal
    show Quinn happy at left
    "You spend all year working on a big science fair project."
    "At the state finals, you win first place — and a scholarship!"
    jump ending

# ---------- PARTY PATH ----------
label party_path:
    hide Quinn normal
    show Quinn happy at left
    "You go to every party, skip class, and barely open a textbook."
    "The school year flies by in a blur."

    menu:
        "One weekend, you're invited to two events at once. What do you do?"
        "Go to the biggest party of the year":
            jump party_big
        "Stay home and recover for once":
            jump party_home

label party_big:
    image bg party = "Frat_party.jpg"
    scene bg party
    hide Quinn normal
    show Quinn happy at left
    play music "<from 18>Party_music.mp3"
    "You party harder than ever. The next morning, you wake up late for finals!"
    "You barely scrape by with passing grades, but you have wild stories to tell."
    jump ending

label party_home:
    image bg library = "library.jpg"
    scene bg library
    play music "<from 30>library_music.mp3"
    hide Quinn normal
    show Quinn happy at left
    "You stay home and realize you've been falling behind."
    "You catch up just enough to graduate — but you're proud you made the effort."
    jump ending

# ---------- DROPOUT PATH ----------
label dropout_path:
    hide Quinn normal
    show Quinn happy at left
    "One morning, you decide you're done. You walk out of school and never come back."

    menu:
        "What do you do after dropping out?"
        "Get a job and start earning money":
            jump dropout_job
        "Travel and live freely":
            jump dropout_travel

label dropout_job:
    image bg job = "classroom_job.jpg"
    scene bg job
    play music "<from 52>classroom_music.mp3"
    hide Quinn normal
    show Quinn happy at left
    "You work long hours at a local shop. It's tough, but you earn independence."
    "Eventually, you save enough to rent your own place."
    jump ending

label dropout_travel:
    image bg mts = "hitchike_mts.png"
    scene bg mts
    play music "<from 5>mts_music.mp3"
    hide Quinn normal
    show Quinn happy at left
    "You hitchhike, couch-surf, and meet interesting people everywhere."
    "You learn a lot about life — just not from books."
    jump ending

# ---------- UNIVERSAL ENDING ----------
label ending:
    scene bg room
    hide Quinn happy
    show Quinn normal at left
    with fade
    stop music

    "Your path is set."
    if path == "academics":
        "You chose academics — trading fun for a future full of opportunity."
    elif path == "party":
        "You chose parties — wild nights and unforgettable memories."
    elif path == "dropout":
        "You chose freedom — a life outside the classroom."

    "No going back. This was your one high school life."
    "The end... or is it?."

    return
