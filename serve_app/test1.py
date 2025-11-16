from ray import serve

@serve.deployment
class Greeter:
    def __init__(self, msg="Hello"):
        self.msg = msg

    def __call__(self, request):
        return {"message": self.msg}

app = Greeter.bind(msg="Hello World From Ray!")
