
from __future__ import annotations

import attrs
import tcod.console
import tcod.event

import g
from game.components import Gold, Graphic, Position
import game.constants
from game.tags import IsItem, IsPlayer

@attrs.define()
class InGame:
    """Primary in-game state."""

    def on_draw(self, console: tcod.console.Console) -> None:
        (player,) = g.world.Q.all_of(tags=[IsPlayer])

        #entity drawing
        for entity in g.world.Q.all_of(components=[Position, Graphic]):
            pos_offset = player.components[Position] - (entity.components[Position].x, entity.components[Position].y)
            draw_pos = pos_offset + game.constants.VIEWPORT_CENTER

            br = game.constants.VIEWPORT_BOTTOM_RIGHT
            tl = game.constants.VIEWPORT_TOP_LEFT
            if ((0 <= draw_pos.x < br[0] and 0 <= draw_pos.y < br[1]) and (draw_pos.x > tl[0] and draw_pos.y > tl[1])) == False:
                #entity is out of viewport bounds, so we skip drawing
                continue

            graphic = entity.components[Graphic]
            console.rgb[["ch", "fg"]][draw_pos.y, draw_pos.x] = graphic.ch, graphic.fg
            # the array is in C row-major memory order for some reason, so we do yx instead of xy

        if text := g.world[None].components.get(("Text", str)):
            console.print(x=0, y=console.height - 1, string=text, fg=(255,255,255), bg=(0,0,0))

    def on_event(self, event: tcod.event.Event) -> None:
        (player,) = g.world.Q.all_of(tags=[IsPlayer])
        match event:
            case tcod.event.Quit():
                raise SystemExit
            case tcod.event.KeyDown(sym=sym) if sym in game.constants.DIRECTION_KEYS:
                new_pos = player.components[Position] + game.constants.DIRECTION_KEYS[sym]
                #if new_pos <= MOVEMENT_AREA_BOUNDS_TOP_LEFT or new_pos >= MOVEMENT_AREA_BOUNDS_BOTTOM_RIGHT:
                    #text = "You cannot move further in this direction."
                    #g.world[None].components[("Text", str)] = text
                    #player didn't move so no reason to check
                    #return

                player.components[Position] = new_pos
                #player moved so we check for stuff
                for gold in g.world.Q.all_of(components=[Gold], tags=[player.components[Position], IsItem]):
                    player.components[Gold] += gold.components[Gold]
                    text = f"Picked up {gold.components[Gold]}g, total {player.components[Gold]}g"
                    g.world[None].components[("Text", str)] = text
                    gold.clear()
