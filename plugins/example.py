from plugins import Plugin

class ExamplePlugin(Plugin):
    name = "example"
    desc = "Example plugin"
    ver = "1.0.0"
    
    def execute(self, *args, **kwargs):
        return {"status": "success"}
