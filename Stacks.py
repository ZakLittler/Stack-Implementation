#   Stacks
#   Zak Littler
#   16/12/25, 17/12/25
#   OCR AS Computer Science

#

#   - Imports -

import random, time


#   - Constants -




#   - Global Variables -

stack = [None] * 25
top = -1


#   - Sub-Programs -

def is_empty():
    
    """
    Finds if the stack is empty and returns a boolean case based on the result.
    """
    
    if top <= -1:
        return True

    return False


def is_full():
    
    """
    Finds if the stack is full and returns a boolean case based on the result.
    """
    
    if top >= len(stack) - 1:
        return True

    return False


def push(item):
    
    """
    Runs first the 'is_full()' check to find if an overflow error should fire,
    if not an overflow, sets the next empty as the new top item in the stack.
    """
    global stack
    global top

    if not is_full():
        top += 1
        stack[top] = item
        return

    print("Stack Overflow")
    

def pop():
    
    """
    Runs first the 'is_empty()' check to find if an underflow error should fire,
    if not an underflow, sets the top item as empty and moves the top pointer down
    the stack.
    """
    
    global stack
    global top

    if not is_empty():
        stack[top] = None
        top -= 1
        return

    print("Stack Underflow")
    

def peek():
    
    """
    Finds and returns the top item in the stack.
    """
    
    return stack[top]


#   - Main Program -

try:
    """
    Runs stack funtions indefinitely to simulate pushing and popping in the stack.
    """
    
    while True:
        
        sel = random.randint(1,3)
        
        if sel == 1:
            print("Push")
            push(random.randint(0,100))
            
        elif sel == 2:
            print("Pop")
            pop()
            
        else:
            print("Peek")
            print(peek())

        print(stack)
        print()
        time.sleep(1)

except Exception as e:
    print("Error Occured", e)
