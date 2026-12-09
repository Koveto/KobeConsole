class Move:

    def __init__(
        self,
        name,
        move_type,
        category,
        accuracy,
        power,
        priority=0,
        note="",
        description="",
        effects=None
    ):

        self.name = (
            name
        )

        self.type = (
            move_type
        )

        self.category = (
            category
        )

        try:

            self.accuracy = int(
                accuracy
            )

        except (
            TypeError,
            ValueError
        ):

            self.accuracy = 0

        try:

            self.power = int(
                power
            )

        except (
            TypeError,
            ValueError
        ):

            self.power = 0

        try:

            self.priority = int(
                priority
            )

        except (
            TypeError,
            ValueError
        ):

            self.priority = 0

        self.note = str(
            note
        ).strip()

        self.description = str(
            description
        ).strip()

        if isinstance(
            effects,
            list
        ):

            self.effects = [
                effect.copy()
                for effect in effects
                if isinstance(
                    effect,
                    dict
                )
            ]

        else:

            self.effects = []