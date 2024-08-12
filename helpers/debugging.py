import time

minLevelToLog = 0
debugging = True  # Use to by pass validation steps mostly used during dev

cntTradTasks = 0


def debugCntTradTasks():
    time.sleep(0.2)
    global cntTradTasks
    cntTradTasks += 1
    print("cntTradTasks remaining = " + str(cntTradTasks))


def debugCntTradTasks_minus():
    global cntTradTasks
    cntTradTasks -= 1
    print("cntTradTasks left = " + str(cntTradTasks))


def log_error(message, level=0, timeToSleep=0):
    if level < minLevelToLog:
        return

    print("\n")

    if level == 0:
        print(message)
    elif level == 1:
        print("--- Verbose :" + message)
    elif level == 2:
        print("*** Debug :" + message)
    elif level == 3:
        print("$$$$$$$$$$$   " + message)
    elif level == 4:
        print(
            "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
        )
        print(
            "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
        )
        print("$$$$$$$$$$$ " + message + " $$$$$$$$$$")
        print(
            "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
        )
        print(
            "$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$"
        )

    time.sleep(timeToSleep)
