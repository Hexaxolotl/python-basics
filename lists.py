

from rich.console import Console


console = Console(highlight=False)


orange = (255, 165, 0)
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

teal = [0, 128, 128]
print(teal)
print(teal[0])

def show (name, color):
    """show will show the name of the color and what color it is"""
    r,g,b = color

    console.print(f"{name} {color}", style= f"rgb({r},{g},{b})")
show("orange", orange)
show("teal", teal)

def dim(color):
    """Return the color at half strength, in whole numbers."""
    dimmed = []
    for channel in color:
        dimmed.append(channel // 2)
    return dimmed

show("dim orange", dim(orange))
show("dim teal", dim(teal))

def lighten(color):
    """Return the color at a lighten, in a whole number."""
    lightened = []
    for channel in color:
        lightened.append((channel + 255)// 2)
    return lightened

show("lighten orange", lighten(orange))
show("lighten teal", lighten (teal))

def invert(color):
    """Return the color at a inverted color, in a whole number"""
    inverted = []
    for channel in color:
        inverted.append(255 - channel)
    return inverted

show("invert orange", invert(orange))
show("invert teal", invert(teal))

from_ai = [255 - c for c in orange]
print(invert(orange) == from_ai)