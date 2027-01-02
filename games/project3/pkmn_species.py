class PokemonSpecies:

    def __init__(
        self,
        no,
        name,
        types,
        stats,
        moves,
        evolution=None
    ):

        self.no = no
        self.name = name

        self.types = types

        self.stats = stats

        self.moves = moves

        self.evolution = (
            evolution
            if isinstance(evolution, dict)
            else {"from": None, "to": []}
        )

        # Species.moves stays canonical; this is populated by load_species.
        self.available_moves = list(moves)
