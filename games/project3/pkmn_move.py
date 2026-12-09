class Move:

    def __init__(
        self,
        name,
        move_type,
        category,
        accuracy,
        power,
        priority=0,
        note=""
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

        self.accuracy = (
            accuracy
        )

        self.power = (
            power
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
        )