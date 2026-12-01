import ast
from pathlib import Path

from grpc_tools import protoc


class RemoveDocstrings(ast.NodeTransformer):
    def clean(self, node):
        self.generic_visit(node)
        if ast.get_docstring(node, clean=False) is not None:
            node.body.pop(0)
        if not node.body:
            node.body.append(ast.Pass())
        return node

    visit_Module = clean
    visit_ClassDef = clean
    visit_FunctionDef = clean
    visit_AsyncFunctionDef = clean


def main():
    root = Path(__file__).resolve().parent
    result = protoc.main([
        "grpc_tools.protoc",
        f"-I{root}",
        f"--python_out={root}",
        f"--grpc_python_out={root}",
        str(root / "service.proto"),
    ])
    if result != 0:
        raise SystemExit(result)
    for name in ("service_pb2.py", "service_pb2_grpc.py"):
        path = root / name
        tree = ast.parse(path.read_text(encoding="utf-8"))
        tree = RemoveDocstrings().visit(tree)
        path.write_text(ast.unparse(tree) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
