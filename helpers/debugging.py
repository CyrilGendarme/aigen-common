import time

minLevelToLog = 2
debugging = True  # Use to by pass validation steps mostly used during dev
cntTradTasks = 0


def debugCntTradTasks():
    time.sleep(0.2)
    global cntTradTasks
    cntTradTasks += 1
    custom_log("cntTradTasks remaining = " + str(cntTradTasks), 1)


def debugCntTradTasks_minus():
    global cntTradTasks
    cntTradTasks -= 1
    custom_log("cntTradTasks left = " + str(cntTradTasks), 1)


def custom_log(message, level=0, timeToSleep=0):
    if level < minLevelToLog:
        return

    print("\n")

    # Pure dev
    if level == 0:
        print(message)
    # To trace things
    elif level == 1:
        print("--- Verbose :" + message)
    # Used for logging critical stuff after deployement
    elif level == 2:
        print("*** Debug :" + message)
    # Informational
    elif level == 3:
        print("$$$$$$$$$$$   " + message)
    # Errors, should not happen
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
