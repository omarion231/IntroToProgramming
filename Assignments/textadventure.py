def start_adventure():
    print("You load into Rocket League, what gamemode are you queueing?:")
    print("1. Solo")
    print("2. Doubles")
    print("3. Don't queue, go outside and get some fresh air")

    choice = input("> ")

    if choice == "1":
        enter_1v1()
    elif choice == "2":
        enter_2v2()
    elif choice == "3":
        go_outside()
    else:
        print("Invalid choice. Try again.")
        start_adventure()

def enter_1v1():
    print("You enter a GC 1v1 match and face your opponent...")
    print("1.fake kickoff")
    print("2.go for kickoff.")
    print("3.leave the match.")

    choice = input("> ")
    if choice == "1":
       fake_kickoff()
    elif choice == "2":
       go_kickoff()  
    elif choice == "3":
       leave_match()
    else:
        print("Invalid choice. Try again.")
        enter_1v1()
        
def fake_kickoff():    
    print("You fake kickoff and your opponent reads the fake and scores!, 1-0")
    fake_kickoff_again()

def go_kickoff():   
    print("You go for kickoff and score an flip reset musty double tap goal!")    
    kickoff2()

def leave_match():
    print("You leave the match and get off for the day, your story ends here.bum ending")
 #bum ending 

def kickoff2():
    print("1. report the player for cheating for no reason and continue playing")
    print("2. say gg and continue playing")
    print("3. say a not nice thing in the chat and continue playing")

    choice = input("> ")
    if choice == "1":   
        report_player()
    elif choice == "2": 
        say_gg()
    elif choice == "3":        
        say_not_nice_thing()
    else:
        print("Invalid choice. Try again.")
        kickoff2()

def report_player():    
    print("You report the player for cheating and it does nothing, what do you do next?")
    report_player_ending()

def report_player_ending():
    print("1. play with your life on the line and continue playing")
    print("2. swear at epic games for not banning the cheater")
    
    choice = input("> ")
    if choice == "1":
        play_with_life_on_line()
    elif choice == "2":
        swear_at_epic_games()
    else:
        print("Invalid choice. Try again.")
        report_player_ending()


def play_with_life_on_line():
    print("You play with your life on the line and continue playing, you got into over time what play do you do?")
    life_on_line()

def life_on_line():
    print("1. go for a quad reset musty double tap goal")
    print("2. go for an air dribble bump")


    choice = input("> ")
    if choice == "1":   
        flow_state()
    elif choice == "2": 
        air_dribble_bump()
    else:
        print("Invalid choice. Try again.")
        life_on_line()

def flow_state():    
    print("You go for a quad reset musty double tap goal and score, you enter flow state and win the match,this is your journey to pro, what will you do next?")
    pro_player()
    pass
def air_dribble_bump():    
    print("You go for an air dribble bump but your opponent reads it, suprisngly he gets banned right before he scores,lucky ending!")
    # lucky ending
    pass

def swear_at_epic_games():
    print("You swear at epic games for not banning the cheater and get banned for 2 weeks, you end up crying yourself to sleep, depression ending")
    #depression ending

def say_gg():
    print("You say gg and continue playing, but you procced to get rekt and decide to say smomething before the match ends...")
    gg()

def gg():    
    print("1. say go overtime, no balls ")
    print("2. say good job kid you played well")
    print("3. say a not nice thing in the chat")

    choice = input("> ")
    if choice == "1":   
        say_go_overtime()
    elif choice == "2": 
        say_gg_kid()
    elif choice == "3":        
        say_not_nice_thing()
    else:
        print("Invalid choice. Try again.")
        gg()

def say_go_overtime():    
    print("You say go overtime, no balls and proceed to win, turns out it was a cheater aswell, +1000 aura ending")
    #aura ending
def say_gg_kid():    
    print("You say good job kid you played well, the opponet reveals he was cheating and gives you the win, little does he know who you really are..,who am i??? ending")
    #who am i??? ending
    


def fake_kickoff_again():   
    print("You are not happy about your opponent reading your fake kickoff and scoring, you decide to ...")
    print("1. fake kickoff again")
    print("2. go for kickoff again")
    print("3. say a not nice thing in the chat and go for kickoff again")

    choice = input("> ")
    if choice == "1":
       fake_kickoff_3rd()   
    elif choice == "2":
         go_kickoff_again()
    elif choice == "3":
        say_not_nice_thing()
    else:
        print("Invalid choice. Try again.")
        fake_kickoff_again()    

def fake_kickoff_3rd():    
    print("You fake kickoff again and your opponent reads the fake again and scores again!, 2-0")
    fake_kickoff_4th()
   

def go_kickoff_again():    
    print("You go for kickoff again and score another flip reset musty double tap goal!")

def say_not_nice_thing():    
    print("You say a not nice thing in the chat and get banned, you decide to do something bout it...")
    anger_moment()

def anger_moment():    
    print("1. call your best friendo and vent to him for getting banned for sayin GG 3 times in a row")
    print("2. Become an epic games employee")

    choice = input("> ")
    if choice == "1":   
        calm_down()
    elif choice == "2": 
        become_epic_games_employee()
    else:
        print("Invalid choice. Try again.")
        anger_moment()

def calm_down():    
    print("You call your best friendo and vent to him for getting banned for sayin GG 3 times in a row, he tells you to calm down and that you will get unbanned soon, you end up calming down and going outside to get some fresh air, your story doesn't end here, you have more options to choose from outside...")
    go_outside()
def become_epic_games_employee():    
    print("You become an epic games employee and end up banning all the cheaters in the game, you end up becoming a legend in the rocket league community, Awesome ending!")
    #legend ending continue it

def fake_kickoff_4th():    
    print("You are not happy about your opponent reading your fake kickoff again and scoring again, you decide to ...")
    print("1. stop playing cringe and play the rest of the match normally")
    print("2. freestyle the rest of the match")
    print("3. don't play the rest of the match")

    choice = input("> ")
    if choice == "1":
        play_normally()   
    elif choice == "2":
        go_freestyle()
    elif choice == "3":
        dont_play()
    else:
        print("Invalid choice. Try again.")
        fake_kickoff_4th()
        
def play_normally():    
    print("You stop playing cringe and play the rest of the match normally, you end up losing 5-2, you end up smashing up your setup and crying yourself to sleep, depression ending")
    #ending

def go_freestyle():    
    print("your opponent was using an ai bot and they turned off the bot to frestyle the rest of the match, you end up winning 3-2 and become a pro tas freestyler, senju 2.0 ending")
    #freestyler ending continue it

def dont_play():
    print("you don't play the rest of the match and decide to go outside and get some freshh air, your story doesn't end here, you have more options to choose from outside...")
    go_outside()

#past this point is the 2v2 and outside options
def enter_2v2():
    print("You enter a SSL 2v2 match and have Retals on your team vs. Tawk and Daniel, what do you do?")
    print("1. ask for a sign and play the match")
    print("2. say wow and continue playing")
    print("3. hard sweat and try to win the match")

    choice = input("> ")
    if choice == "1":   
        ask_for_sign()
    elif choice == "2": 
        say_wow()   
    elif choice == "3":
        hard_sweat()
    else:
        print("Invalid choice. Try again.")
        enter_2v2()

def ask_for_sign():    
    print("You ask for a sign and Tawk says no problem, Daniel egos you and retals says i gotchu, how do you play out the rest of the match?")
    sign_route()

def sign_route():
    print("1. tell retals sorry")
    print("2. play around retals the rest of the match")
    print("3. ff and say you don't want to play with retals")

    choice = input("> ")
    if choice == "1":   
        retals_sorry()
    elif choice == "2": 
        play_around_retals()   
    elif choice == "3":
        ff_and_say_you_dont_want_to_play_with_retals()
    else:
        print("Invalid choice. Try again.")
        sign_route()

def retals_sorry():    
    print("You tell retals sorry and he says its fine, you end up playing the rest of the match and lose 3-4, you almost comeback and ask retals for one thing what is it?")
    print("1. ask retals to play till L")
    print("2. ask retals if you got the sign")
    print("3. ask retals for an add and to play till L")

    choice = input("> ")
    if choice == "1":   
        play_till_L()
    elif choice == "2": 
        ask_for_sign_again()
    elif choice == "3":
        ask_for_add_and_play_till_Loser()   
    else:
        print("Invalid choice. Try again.")
        retals_sorry()

def ask_for_sign_again():    
    print("You ask retals if you got the sign and he says yeah, signed by retals, good job ending i guess..")

def ask_for_add_and_play_till_Loser():    
    print("He says, no sorry, leaves but still signs you, so close yet so far ending")


def play_around_retals():    
    print("You play around retals the rest of the match and end double demoing daneil and tawk for the win, you almost comeback and ask retals for one thing what is it?")
    print("1. ask retals to play till L")
    print("2. ask retals if you got the sign") 
    print("3. ask retals for an add and to play till L")

    choice = input("> ")
    if choice == "1":
        play_till_L()
    elif choice == "2": 
        ask_for_sign_again()
    elif choice == "3": 
        ask_for_add_and_play_till_L()
    else:
        print("Invalid choice. Try again.")
        play_around_retals()

def play_till_L():
    print("You ask retals to play till L and he says sure, you end up playing with retals and go 2-1, you gain some exposure since he was recording, exposure ending")

def ask_for_sign_again():    
    print("You ask retals if you got the sign and he says yeah, signed by retals, good job ending i guess..")

def ask_for_add_and_play_till_L():
    print("You ask retals for an add and to play till L and he says sure, you end up playing with retals and go 5-1 and get more pros to add you, you are now going towards pro, what do you do next?")
    pro_player()

def ff_and_say_you_dont_want_to_play_with_retals():    
    print("You ff and say you don't want to play with retals, you end upnot getting the sign and drop -100 mmr, bad tm8 ending")


def say_wow():   
    print("You say wow and continue playing, you end up having a bad game cause your nervous but it goes to overtime,what do you do?")
    print("1. go for a flip reset")
    print("2. go for a fake flick")
    print("3. play it safe and go for a clear")

    choice = input("> ")
    if choice == "1":   
        go_for_flip_reset()
    elif choice == "2":
        go_for_fake_flick()
    elif choice == "3": 
        play_safe_and_clear()
    else:
        print("Invalid choice. Try again.")
        say_wow()

def go_for_flip_reset():
    print("You go for a flip reset and get it but get dunked off the ceiling and lose the game 3-4, lost ending")

def play_safe_and_clear():
    print("Daniel zouches the clear and double pops on your head and you insta leave, clipped on ending")



def go_for_fake_flick():    
    print("You go for a fake flick and your opponent does not read it  & gets faked out and now you have a 1v1, what do you do?")
    print("1. air dribble bump")
    print("2. pass to retals")

    choice = input("> ")
    if choice == "1":
        air_bump()
    elif choice == "2":
        pass_to_retals()
    else:
        print("Invalid choice. Try again.")
        go_for_fake_flick()
        
def air_bump():    
    print("You go for an air dribble bump and get it, you end up winning the game 5-4, you are now in the spotlight, you are now on the way to pro, what do you do next?")
    pro_player()

def pass_to_retals():    
    print("You pass to retals and he misses the shot and you lose, retals say's sorry but compliments you, GG ending")
    


def hard_sweat():
    print("You hard sweat and just end up getting in retals way and are trailing 0-4, what's your next move?")
    print("1. blame it on retals and dip")
    print("2. LOCK IN")

    choice = input("> ")
    if choice == "1":
        bad_retals()
    elif choice == "2":
        LOCK_IN()
    else:
        print("Invalid choice. Try again.")
        hard_sweat()

def bad_retals():
    print("Retals says ?? before you leave and now you are known as a trash toxic player in the community such as Elias-san, Genuine worst ending don't play my code no more")

def LOCK_IN():
    print("You lock tf in and comeback with retals and are winning 5-4 with 10 seconds left, Tawk is airdribbling towards your net, What do you do?")
    LOCK_IN_WITH_RETALS()

def LOCK_IN_WITH_RETALS():
    print("1. Jump directly towards the ball to force")
    print("2. Go up and challenge the high")
    print("3. Jump and force the ball backboard")

    choice = input(">")
    if choice == "1":
        Force_ball()
    elif choice == "2":
        High_ball()
    elif choice == "3":
        Backboard_force()
    else:
        print("Invalid choice. Try again")
        LOCK_IN_WITH_RETALS()

def Force_ball():
    print("You force Tawk to pop it over you and the ball goes crossbar and out, YOU WIN!, win ending")

def High_ball():
    print("You get flip reset mustyed on your head and got to overtime and lose, Your fault, Trash ah jit ending")

def Backboard_force():
    print("You force the ball backboard and give your tm8 a free save, awesome sauce tm8 ending")


def go_outside():
    print("You go outside and get some fresh air, what do you do next?")
    print("1. go back inside to greet your family")
    print("2. go to back inside to sleep") 
    print("3. go take a run outside")

    choice = input("> ")
    if choice == "1":    
        greet_family()
    elif choice == "2":
        go_sleep()      
    elif choice == "3":
        go_for_run()   
    else:
        print("Invalid choice. Try again.")
        go_outside()

def greet_family():    
    print("You go back inside to greet your family, they are gone?,you decide to take a nap")
    what_happened_to_family()

def go_sleep():   
    what_happened_to_family()

def what_happened_to_family():
    print("1. you go to the mirror")
    print("2. go back to sleep")  

    choice = input("> ")
    if choice == "1":    
        go_to_mirror()
    elif choice == "2":     
        go_to_sleep()
    else:
        print("Invalid choice. Try again.")
        what_happened_to_family()

def go_to_mirror():
    print("You go to the mirror and see a reflection of yourself, you ask who are you?, the reason your family is gone is because you are in a coma, you end up waking up and realizing that you have been in a coma for 10 years, you remeber what happnended to everyone you love, True ending!")

def go_to_sleep():
    print("You go back to sleep then realize what your are, but you can't escape reality, you *******, ******* ending")
    #sleep ending 

def go_for_run():
    print("You go for a run outside, everyone is staring at you, what do you do?")
    print("1. ignore them and keep running")
    print("2. ask them why they are staring at you")
    print("3. confront them")

    choice = input("> ")
    if choice == "1":
        ignore_and_run()
    elif choice == "2":
        ask_why()
    elif choice == "3":
        confront()
    else:
        print("Invalid choice. Try again.")
        go_for_run()

def ignore_and_run():    
    print("You ignore them and keep running, you end up so fast and fall through the ground,whatsss hapenning ending")

def ask_why():    
    print("You ask them why they are staring at you, they tell you that you are invisible, you end up being invisible for the rest of your life, invisible ending")

def confront():
    print("You confront them and they reveal that you are in a coma, you end up waking up and realizing that you have been in a coma for 10 years, you remember what happnended to everyone you love, True ending!")

def pro_player():
    print("You are now on your way to the pro scene, 3 teams want to hvae you, Who do you pick?")
    print("1. NRG")
    print("2. FaZe")
    print("3. Geng G")

    choice = input(">")
    if choice == "1":
        NRG()
    elif choice == "2":
        FaZe()
    elif choice == "3":
        Geng_G()
    else:
        print("Invalid Choice. Try again.")
        pro_player()

def NRG():
    import random 
    roll = random.randint(1, 10)
    print(roll)
    if roll <= 2:
        print("you join NRG and lose in the finals of the boston major, major loss ending")
    else:
        print("you join NRG and win the boston 2x and become a star player, Dream ending")

def FaZe():
    import random 
    roll = random.randint(1, 10)
    print(roll)
    if roll <= 8:
        print("you join FaZe and don't make the major, FaZe loss ending")
    else:
        print("you join FaZe and somehow get to the Boston Major finals but miss an open net and lose, best outcome for trash FaZe ending")

def Geng_G():
    import random 
    roll = random.randint(1, 10)
    print(roll)
    if roll <= 5:
        print("you join Geng G and lose in the semi finals of the Boston Major, semi's loss ending")
    else:
        print("you join Geng G and win 1x Boston Major, becoming a staple in the Rocket League community")

start_adventure()

