from pybricks.hubs import PrimeHub
from pybricks.parameters import Button
from pybricks.tools import wait

hub = PrimeHub()
hub.system.set_stop_button(Button.BLUETOOTH)
RUNS = (
    "FlipTheRock",
    "DroneSurvey",
    "CheckingLuckyLeavesAndReachingRoots",
    "LuckyLeavesAndExplodingSeeds",
    "TangledAndResearchPlatform",
    "BiochetricArchitecture",
    "ForestElder",
)

selected = 1
hub.display.number(selected)

while True:
    pressed = hub.buttons.pressed()

    if Button.LEFT in pressed:
        selected -= 1
        if selected < 1:
            selected = len(RUNS)
        hub.display.number(selected)
        while Button.LEFT in hub.buttons.pressed():
            wait(10)

    elif Button.RIGHT in pressed:
        selected += 1
        if selected > len(RUNS):
            selected = 1
        hub.display.number(selected)
        while Button.RIGHT in hub.buttons.pressed():
            wait(10)

    elif Button.CENTER in pressed:
        while Button.CENTER in hub.buttons.pressed():
            wait(10)
        break

    wait(10)

if selected == 1:
    import FlipTheRock
elif selected == 2:
    import DroneSurvey
elif selected == 3:
    import CheckingLuckyLeavesAndReachingRoots
elif selected == 4:
    import LuckyLeavesAndExplodingSeeds
elif selected == 5:
    import TangledAndResearchPlatform
elif selected == 6:
    import BiochetricArchitecture
elif selected == 7:
    import ForestElder

