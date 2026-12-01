from __future__ import annotations

import tcod.context
import tcod.console
import tcod.event
import tcod.tileset

import g
import game.constants
import game.states
import game.world_tools


def main() -> None:
    tileset = tcod.tileset.load_tilesheet(
        "assets/Alloy_curses_12x12.png", columns=16, rows=16, charmap=tcod.tileset.CHARMAP_CP437
    )
    tileset += tcod.tileset.procedural_block_elements(shape=tileset.tile_shape)
    console = tcod.console.Console(game.constants.CONSOLE_SIZE_X, game.constants.CONSOLE_SIZE_Y)
    g.world = game.world_tools.new_world()
    state = game.states.InGame()
    with tcod.context.new(tileset=tileset) as g.context:
        while True:
            console.clear()
            state.on_draw(console)
            g.context.present(console)
            for event in tcod.event.wait():
                state.on_event(event)


if __name__ == "__main__":
    main()
