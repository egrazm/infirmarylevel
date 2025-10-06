from pathlib import Path
from ursina import Ursina, application

application.asset_folder = Path(__file__).parent / 'source'
app = Ursina()
import sys, site
sys.path.append(site.getusersitepackages())

from level2 import Game
Game()
app.run()
