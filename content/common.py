def E(id, title, fn, prompt, starter, hint, solution, inputs, **kw):
    d = {"id": id, "title": title, "fn": fn, "prompt": prompt, "starter": starter,
         "hint": hint, "solution": solution, "inputs": inputs}
    d.update(kw)
    return d

class Course:
    def __init__(self):
        self.LESSONS = []
    def lesson(self, title, content, exercises):
        self.LESSONS.append({"title": title, "content": content, "exercises": exercises})
