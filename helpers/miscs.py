import random
import mains.mains_vars as mains_vars

def trueOneOnFourTimes():
    
    if not mains_vars.hasToTalkAboutBrand :
        return False
    
    random_number = random.randint(0, 3)
    if (random_number == 0):
        return True
    else:
        return False
    


