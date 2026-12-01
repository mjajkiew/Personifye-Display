import arcade
import arcade.gui

class LimitedUIInputText(arcade.gui.UIInputText):
    def __init__(self, *args, max_num=35, **kwargs):
        super().__init__(*args, **kwargs)
        self.max_num = max_num

    def on_event(self, event: arcade.gui.UIEvent) -> bool | None:
        #get the keystroke first
        super().on_event(event)
        #update text, if the input is a number between 0-35, its valid and can be type
        try:
            if(int(self.text) <= self.max_num and int(self.text) >= 0):
                self.text = self.text
            else:
                self.text = str("")
        except:
            self.text = str("")

            
        return False
