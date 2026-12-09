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
        effects=None,
        critical_stage=0,
        always_critical=False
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

        self.accuracy = max(
            0,
            min(
                100,
                self.accuracy
            )
        )

        try:

            self.power = int(
                power
            )

        except (
            TypeError,
            ValueError
        ):

            self.power = 0

        self.power = max(
            0,
            self.power
        )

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

        #
        # Critical-hit metadata.
        #
        # Stage 0:
        #   Ordinary critical-hit rate.
        #
        # Stage 1:
        #   High-critical-ratio move.
        #
        # Stage 2:
        #   Further increased critical-hit rate.
        #
        # Stage 3 or higher:
        #   Guaranteed critical hit.
        #

        try:

            critical_stage = int(
                critical_stage
            )

        except (
            TypeError,
            ValueError
        ):

            critical_stage = 0

        self.critical_stage = max(
            0,
            min(
                3,
                critical_stage
            )
        )

        #
        # Avoid bool("False"), which would incorrectly produce True.
        #

        if isinstance(
            always_critical,
            bool
        ):

            self.always_critical = (
                always_critical
            )

        elif isinstance(
            always_critical,
            str
        ):

            self.always_critical = (
                always_critical.strip().lower()
                in (
                    "true",
                    "1",
                    "yes"
                )
            )

        else:

            self.always_critical = bool(
                always_critical
            )