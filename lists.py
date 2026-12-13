

from rich.console import Console
console = Console(highlight=False)


orange = (255, 165, 0)
print(orange)
print(orange[0])
print(orange[1])
print(len(orange))

for channel in orange:
    print(channel)

moss = [75,110,60]
print(moss)
print(moss[0])
print(moss[1])
print(len(moss))

for channel in moss:
    print(channel)

sage = [115, 145, 105]
print(sage)
print(sage[0])
print(sage[1])
print(len(sage))

for channel in sage:
    print(channel)

forest = [34, 85, 45]
print(forest)
print(forest[0])
print(forest[1])
print(len(forest))

for channel in forest:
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
console.print ("moss", style="rgb(75,110,60)")
console.print ("sage", style= "rgb(115,145,105)")
console.print ("forest", style = "rgb(34,85,45)")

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
show("dim moss", dim(moss) )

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


def posterize(color):
    """Return the color with every channel pushed to 0 or 255"""
    posterized = []
    for channel in color:
        if channel>= 140:
            posterized.append(255)
        else:
            posterized.append(0)

    return posterized


show("posterize orange", posterize(orange))
show("posterize teal", posterize(teal))
show("posterize moss", posterize(moss))
show("posterize sage", posterize(sage))
show("posterize forest", posterize(forest))




function dim(color){
    const dimmed = [];
    for (const channel of color){
        dimmed.push(Math.floor(channel/2))
    }
    return dimmed;
}