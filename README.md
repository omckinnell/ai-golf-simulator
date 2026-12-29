# AI Golf Shot Simulator

A golf shot simulator in Python that teaches itself to hit the target. It launches 100 balls at random angles, keeps the best shot, and tries small variations on it each generation until it closes in.

I wrote the physics from scratch, including the vector math. Pygame only handles the drawing.

![Mini golf mode, first generation](images/mini-golf-generation-1.png)

*Mini golf mode: 1,000 putts in the first generation, on a course with walls, a hill and a valley.*

## Modes

| Run this | What it does |
| --- | --- |
| `python normalGolfGraphics.py` | Full shots with gravity, drag and spin. Searches for the launch angle that lands closest to 160 m. |
| `python moonGolfGraphics.py` | Shots under lunar gravity with no air, hit onto a 25° slope. Searches for the longest shot. |
| `python miniGolfCustomHoleGraphics.py` | Putting with friction, wall bounces, a hill and a valley. Searches for the speed and direction that finish nearest the hole. |

## Run it

You need Python 3 and Pygame.

```bash
pip install -r requirements.txt
python normalGolfGraphics.py
```

Each generation's best shot is printed in the terminal. Close the window to stop.

## How it works

**Physics.** Every ball's position and velocity are updated in steps of 0.01 seconds from the forces on it:

- **Gravity:** set for Earth or the Moon.
- **Drag:** grows with the square of the ball's speed through the air. Wind is supported and set to zero by default (`wind` in `normalGolfEngine.py`).
- **Magnus force:** backspin creates lift, and the spin fades during flight.
- **Bounces (mini golf):** walls reflect the ball with some speed loss and a little randomness.

**Learning.** Each generation of shots is scored by a fitness function. In the full-shot mode, that is distance from the target plus horizontal speed at landing, and lower is better.

- **Full shots and moon golf:** the best shot carries over, and 99 new ones are drawn around its launch angle. The spread narrows each generation.
- **Mini golf:** the best 200 of 1,000 putts carry over, and 800 new ones are copies of them with each speed changed by up to 10%.

In a test run, the full-shot mode settled at a launch angle of about 25.4° and landed within 1 cm of the 160 m target by the third generation. Results vary slightly because the shots are random.

## Files

- `vecClass.py`: 3D vector class with dot and cross products
- `normalGolfEngine.py`, `moonGolfPhysics.py`, `customHolePhysics.py`: physics for each mode
- `normalGolfGraphics.py`, `moonGolfGraphics.py`, `miniGolfCustomHoleGraphics.py`: display and learning loop for each mode
