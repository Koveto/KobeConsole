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
        always_critical=False,
        thaws_user_if_frozen=False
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
                for effect
                in effects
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

        #
        # Certain moves may be selected while the user is frozen.
        #
        # The user thaws immediately and then executes the selected
        # move normally.
        #

        if isinstance(
            thaws_user_if_frozen,
            bool
        ):

            self.thaws_user_if_frozen = (
                thaws_user_if_frozen
            )

        elif isinstance(
            thaws_user_if_frozen,
            str
        ):

            self.thaws_user_if_frozen = (
                thaws_user_if_frozen.strip().lower()
                in (
                    "true",
                    "1",
                    "yes"
                )
            )

        else:

            self.thaws_user_if_frozen = bool(
                thaws_user_if_frozen
            )