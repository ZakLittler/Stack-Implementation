#   Christmas Quiz
#   Zak Littler
#   18/12/25
#   OCR AS Computer Science

#

#   - Imports -




#   - Constants -




#   - Global Variables -

question_library = [["What is the name of the primary antagonist in Die Hard, portrayed by the late Alan Rickman?",["Hans Gruber","Hans","ADMINCHEAT"]],
                    ["In The Nightmare Before Christmas, what name does Jack Skellington call Santa Claus?",["Sandy Claws","Sandy","ADMINCHEAT"]],
                    ["What is the name of Will Ferrell’s character in the movie Elf?",["Buddy", "Buddy the Elf","ADMINCHEAT"]],
                    ["What notable actor plays the voice of the conductor in The Polar Express?",["Tom Hanks","Hanks","ADMINCHEAT"]],
                    ["Which 1982 winter animated film is only 27 minutes long?",["The Snowman","Snowman","ADMINCHEAT"]],
                    ["In total, how many gifts were given by your true love in the twelve days of Christmas song?",["364","Three Hundred and Sixty Four","Three-Hundred and Sixty-Four","Three-Hundred Sixty-Four","Three Hundred Sixty Four","ADMINCHEAT"]],
                    ["What is the only band in the history of the UK singles charts to have achieved Christmas number one twice with the same song?",["Queen","ADMINCHEAT"]],
                    ["In the film Home Alone, which city did the McCallister family visit, leaving the protagonist Kevin him behind?",["Paris","ADMINCHEAT"]],
                    ["What is the name of The Grinch’s dog?",["Max","ADMINCHEAT"]],
                    ["Who played the character Scrooge in The Muppet Christmas Carol?",["Michael Caine","Caine","ADMINCHEAT"]]]

correct = [None] * 10
top = -1


#   - Sub-Programs -


# Stack Subprograms -----

def is_empty():
    
    """
    Finds if the stack is empty and returns a boolean case based on the result.
    """
    
    return top <= -1


def is_full():
    
    """
    Finds if the stack is full and returns a boolean case based on the result.
    """
    
    return top >= len(correct) - 1


def push(item):
    
    """
    Runs first the 'is_full()' check to find if an overflow error should fire,
    if not an overflow, sets the next empty as the new top item in the stack.
    """
    global correct
    global top

    if not is_full():
        top += 1
        correct[top] = item
        return

    print("Stack Overflow")
    

def pop():
    
    """
    Runs first the 'is_empty()' check to find if an underflow error should fire,
    if not an underflow, sets the top item as empty and moves the top pointer down
    the stack.
    """
    
    global correct
    global top

    if not is_empty():
        correct[top] = None
        top -= 1
        return

    print("Stack Underflow")
    

def peek():
    
    """
    Finds and returns the top item in the stack.
    """
    
    return correct[top]


# Main Subprograms -----

def main():
    for question in question_library:

        """
        Runs each question in question_library, printing each question and asking the user for a response
        before checking if that is one of the assigned answers. Then adds True/False to stack 'correct'
        regarding if they got the answer to the question correct in 3 attempts.
        """
        
        print(question[0])
        print()
        ans = input(": ")
        
        found = False

        for i in range(3):
            
            for true in question[1]:
                
                if ans.upper() == true.upper():
                    
                    found = True
                    break

            if found:
                break

            print()
            print("Incorrect")
            ans = input(f"({i + 1} / 3) : ")

        push(found)
        print()
        print()

    summary()


def summary():

    """
    Gives the user a summary of their performance where their boolean result is converted into 'Correct' for True
    and 'Incorrect' for False.
    """
    
    global top
    right = "Incorrect"

    for i in range(10):
        
        if peek():
            right = "Correct"
            
        print(f"Question {(i + 1):^3}:", right)
        pop()



#   - Main Program -

try:
    main()

except Exception as e:
    print("Error Occured", e)
