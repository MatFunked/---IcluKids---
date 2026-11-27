class Navigator:
    def __init__(self, page, state):
        self.page = page
        self.state = state
        self.screens = {}

    def register(self, name, screen_builder):
        if name in self.screens:
            raise ValueError(
                f"La pantalla '{name}' ya está registrada."
            )

        if not callable(screen_builder):
            raise TypeError(
                "screen_builder debe ser una función."
            )

        self.screens[name] = screen_builder

    def navigate(self, screen_name):
        if screen_name not in self.screens:
            raise ValueError(
                f"Pantalla no registrada: {screen_name}"
            )

        new_screen = self.screens[screen_name](
            self,
            self.state,
        )

        self.page.clean()
        self.page.add(new_screen)
        self.page.update()

        self.state.change_screen(screen_name)