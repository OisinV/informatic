import turtle
from pathlib import Path
from PIL import Image

# Assets
AssetPath = Path(__file__).parent

HollowCubeSAPath = AssetPath / "HollowCubeStandalone.gif"
turtle.register_shape(str(HollowCubeSAPath))

test = turtle.Turtle()
test.shape(str(HollowCubeSAPath))
test.color('lightblue')
test.shapesize(20, 20)

test2 = turtle.Turtle()
test2.color('purple')
test2.shapesize(1, 1)

turtle.bgcolor('black')

turtle.mainloop()