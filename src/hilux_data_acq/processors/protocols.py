import typing as t

class Processor[X, Y](t.Protocol):
    def put(self, data: X) -> None:
        ...

    def get(self, *args, **kwargs) -> Y:
        ...

    def reset(self) -> None:
        ...
