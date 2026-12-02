import holehe.modules
import pkgutil

for module in pkgutil.walk_packages(holehe.modules.__path__, "holehe.modules."):
    print(module.name)