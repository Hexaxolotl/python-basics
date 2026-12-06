

from rich.console import Console


console = Console(highlight=False)


orange = [255, 165, 0]
print(orange)
print(orange[0])
print(orange[1])
print(len(orange))

for channel in orange:
    print(channel)


def brightness(color):
    """Returns a channel after adding a channel together"""
    total = 0
    for channel in color:
        total += channel
    return total
print (brightness(orange))
print(sum(orange))

console.print("orange", style ="rgb(255,165,0)")

console.print ("teal", style = "rgb(0,128,128)")