from maigret import MaigretDatabase

from modules.dork_module import DorkModule
from modules.email_analysis import EmailAnalysisModule
from modules.email_breach import EmailBreachModule
from modules.maigret_search import MaigretSearch
from modules.name_search import NameSearchModule
from modules.holehe_search import HoleheModule
from core.report import generate_report

available_modules = [EmailBreachModule(), NameSearchModule(), HoleheModule(), EmailAnalysisModule(), DorkModule(), MaigretSearch()]

target = input("Enter a search target: ").strip()

text = input("Enter a module to run (comma separated): ")

parts = text.split(",")

selected_names = []
for part in parts:
    selected_names.append(part.strip())
print(selected_names)

filtered_modules = []
 

for module in available_modules:
    if module.__class__.__name__ in selected_names:
        filtered_modules.append(module)

print([m.__class__.__name__ for m in filtered_modules])
results = {}   

available_names = []
for module in available_modules:
    available_names.append(module.__class__.__name__)

for name in selected_names:
    if name not in available_names:
        print(f"Warning: unknown module '{name}', skipping")

for module in filtered_modules:
    try:
        results[module.__class__.__name__] = module.run(target)
    except Exception as e:
        results[module.__class__.__name__] = {"Error": str(e)}
        print(f"[skip] {module.__class__.__name__}: {e}")


for name, result in results.items():
    print(f"{name}: {result}")

path = generate_report(target, results)
print("Report saved to", path)

if __name__ == "__main__":
    target = "aleksandar.todorov@gmail.com"
    text = "EmailBreachModule,HoleheModule,NameSearchModule"
