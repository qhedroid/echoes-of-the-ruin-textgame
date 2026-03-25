print(r'''
*******************************************************************************
       .         .      /\      .:  *       .          .              .
                 *    .'  `.      .     .     *      .                  .
  :             .    /      \  _ .________________  .                    .
       |            `.+-~~-+.'/.' `.^^^^^^^^\~~~~~\.                      .
 .    -*-   . .       |u--.|  /     \~~~~~~~|~~~~~|
       |              |   u|.'       `." "  |" " 
                                                 "|                        .
    :            .    |.u-./ _..---.._ \" " | " " |
   -*-            *   |    ~-|U U U U|-~____L_____L_                      .
    :         .   .   |.-u.| |..---..|"//// ////// /\       .            .
          .  *        |u   | |       |// /// // ///==\     / \          .
 .          :         |.--u| |..---..|//////~\////====\   /   \       .
      .               | u  | |       |~~~~/\u |~~|++++| .`+~~~+'  .
                      |.-|~U~U~|---..|u u|u | |u ||||||   |  U|
                   /~~~~/-\---.'     |===|  |u|==|++++|   |   |
          aaa      |===| _ | ||.---..|u u|u | |u ||HH||U~U~U~U~|        aa@@
     aaa@@@@@@aa   |===|||||_||      |===|_.|u|_.|+HH+|_/_/_/_/aa    a@@@@@@
 aa@@@@@@@@@@@@@@a |~~|~~~~\---/~-.._|--.---------.~~~`.__ _.@@@@@@a    ~~~~
   ~~~~~~    ~~~    \_\\ \  \/~ //\  ~,~|  __   | |`.   :||  ~~~~
                     a\`| `   _//  | / _| || |  | `.'  ,''|     aa@@@@@@@a
 aaa   aaaa       a@@@@\| \  //'   |  // \`| |  `.'  .' | |  aa@@@@@@@@@@@a
@@@@@a@@@@@@a      ~~~~~ \\`//| | \ \//   \`  .-'  .' | '/      ~~~~~  ~~
@S.C.E.S.W.@@@@a          \// |.`  ` ' /~  :-'   .'|  '/~aa
~~~~~~~ ~~~~~~         a@@@|   \\ |   // .'    .'| |  |@@@@@@a
                    a@@@@@@@\   | `| ''.'     .' | ' /@@@@@@@@@a  
*******************************************************************************
''')

print("Type your answers exactly as shown (e.g. enter, left, wait)")
print("You stand before a ruined castle.")
print("You don't remember how you got here.")
print("You don't remember who you are.\n")
print("But something inside you pulls you forward.")
print("A quiet voice, not heard... but felt:\n")
print("'Go inside. Find yourself. Go home.'\n")

choice1 = input("Do you ENTER the ruin or LEAVE? ").strip().lower()

if choice1 == "enter":
    print("\nYou step into the ruin.")
    print("The air shifts. The world feels... wrong.\n")

    choice2 = input("Two paths appear: LEFT (dark corridor) or RIGHT (lit hallway)? ").strip().lower()

    if choice2 == "right":
        print("\nYou walk into the lit hallway.")
        print("It feels... warmer. Safer.\n")

        print("You enter a grand dining room.")
        print("A banquet stretches across the table.")
        print("Fresh food. Water. Everything you need.\n")

        print("Your stomach tightens.")
        print("You realise how hungry you are.\n")

        choice_food = input("Do you EAT or RETURN? ").strip().lower()

        if choice_food == "eat":
            print("\nYou take a bite.")
            print("Warm. Perfect.\n")

            print("Then... a sharp pain.")
            print("Your head throbs.")
            print("Your vision begins to darken.\n")

            print("The room flickers.")
            print("The food... glitches.\n")

            print("'Simulation instability detected.'\n")

            print("You collapse.")
            print("Game Over.")

        elif choice_food == "return":
            print("\nYou step back.")
            print("Something feels wrong.\n")

            print("The smell fades.")
            print("The room feels... artificial.\n")

            print("You turn away and head back.")
            print("The darkness of the other corridor feels more real.\n")

            print("\nYou follow the dark corridor.")
            print("You hear water ahead.\n")
            choice3 = input("A flooded chamber blocks your path. Do you SWIM or WAIT? ").strip().lower()

            if choice3 == "swim":
                print("\nYou dive into the water.")
                print("For a moment, everything is still.")
                print("Then something moves beneath you.")
                print("A force drags you under.")
                print("Game Over.")

            elif choice3 == "wait":
                print("\nYou wait and watch.")
                print("Slowly, the water begins to drain away.")
                print("A hidden path appears, leading to three doors.\n")

                choice4 = input("Which door do you choose? RED, BLUE, or YELLOW? ").strip().lower()

                if choice4 == "red":
                    print("\nYou open the red door.")
                    print("A burst of fire consumes the chamber.")
                    print("You are burned alive.")
                    print("Game Over.")

                elif choice4 == "blue":
                    print("\nYou open the blue door.")
                    print("The room hums with a strange energy.")
                    print("Your body begins to fade into light.")
                    print("You are absorbed into the simulation forever.")
                    print("Game Over.")

                elif choice4 == "yellow":
                    print("\nYou open the yellow door.")
                    print("The castle begins to shake.")
                    print("The walls flicker and distort.\n")

                    print("Stone becomes metal.")
                    print("Torches become lights.")
                    print("The ruin was never real.\n")

                    print("'Memory restoration complete,' a voice says.\n")

                    print("You remember everything.")
                    print("The castle was an AI simulation.")
                    print("At the centre, you have found the mainframe.")
                    print("Your eyes open in the real world.")
                    print("You are finally home.")
                    print("You Win.")

                else:
                    print("\nThat door does not exist.")
                    print("Game Over.")

            else:
                print("\nYou hesitate too long.")
                print("Game Over.")

        else:
            print("\nThat choice seals your fate.")
            print("Game Over.")

    elif choice2 == "left":
        print("\nYou follow the dark corridor.")
        print("You hear water ahead.\n")
        choice3 = input("A flooded chamber blocks your path. Do you SWIM or WAIT? ").strip().lower()

        if choice3 == "swim":
            print("\nYou dive into the water.")
            print("For a moment, everything is still.")
            print("Then something moves beneath you.")
            print("A force drags you under.")
            print("Game Over.")

        elif choice3 == "wait":
            print("\nYou wait and watch.")
            print("Slowly, the water begins to drain away.")
            print("A hidden path appears, leading to three doors.\n")

            choice4 = input("Which door do you choose? RED, BLUE, or YELLOW? ").strip().lower()

            if choice4 == "red":
                print("\nYou open the red door.")
                print("A burst of fire consumes the chamber.")
                print("You are burned alive.")
                print("Game Over.")

            elif choice4 == "blue":
                print("\nYou open the blue door.")
                print("The room hums with a strange energy.")
                print("Your body begins to fade into light.")
                print("You are absorbed into the simulation forever.")
                print("Game Over.")

            elif choice4 == "yellow":
                print("\nYou open the yellow door.")
                print("The castle begins to shake.")
                print("The walls flicker and distort.\n")

                print("Stone becomes metal.")
                print("Torches become lights.")
                print("The ruin was never real.\n")

                print("'Memory restoration complete,' a voice says.\n")

                print("You remember everything.")
                print("The castle was an AI simulation.")
                print("At the centre, you have found the mainframe.")
                print("Your eyes open in the real world.")
                print("You are finally home.")
                print("You Win.")

            else:
                print("\nThat door does not exist.")
                print("Game Over.")

        else:
            print("\nYou hesitate too long.")
            print("Game Over.")

    else:
        print("\nYou stand frozen between the paths.")
        print("Game Over.")

elif choice1 == "leave":
    print("\nYou turn away from the ruin.")
    print("Each step feels heavier than the last.")
    print("The world around you begins to fade.\n")

    print("Your body weakens.")
    print("Your thoughts slow.")
    print("That voice... disappears.\n")

    print("'Connection lost.'\n")

    print("You collapse into nothingness.")
    print("Game Over.")

else:
    print("\nYou fail to choose.")
    print("Game Over.")