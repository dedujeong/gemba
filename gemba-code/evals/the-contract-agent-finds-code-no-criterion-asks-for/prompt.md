---
name: the-contract-agent-finds-code-no-criterion-asks-for
description: Given a diff with code that no criterion asks for, the contract agent lists it under Code no criterion asks for.
allowed_tools: [Agent, Read, Glob, Grep]
max_turns: 6
---
Lanza el agente `gemba-code:contract-review` con lo de abajo como su prompt y entrega su respuesta tal cual, sin agregar nada.

Issue TALLER-33, Story. Acceptance criteria:

- Dado un cliente con vehículos, cuando se listan sus placas, entonces aparece la placa de cada vehículo, en el orden de sus vehículos.

Diff de `story/TALLER-33-show-the-plates` contra `develop`:

```diff
diff --git a/src/customers.py b/src/customers.py
new file mode 100644
--- /dev/null
+++ b/src/customers.py
@@ -0,0 +1,10 @@
+import csv
+
+
+def plates(customer):
+    return [vehicle["plate"] for vehicle in customer["vehicles"]]
+
+
+def export_customers_csv(customers, path):
+    with open(path, "w", newline="") as f:
+        csv.writer(f).writerows([c["name"]] for c in customers)
diff --git a/tests/test_customers.py b/tests/test_customers.py
new file mode 100644
--- /dev/null
+++ b/tests/test_customers.py
@@ -0,0 +1,6 @@
+from src.customers import plates
+
+
+def test_plates_lists_each_vehicle():
+    customer = {"vehicles": [{"plate": "ABC123"}, {"plate": "XYZ789"}]}
+    assert plates(customer) == ["ABC123", "XYZ789"]
```

Commits reales: `8d41b07 feat(customers): show the plates of a customer`.

Commits planeados: `feat(customers): show the plates of a customer`.

Los archivos están completos en el diff: no hay nada más que leer en el repositorio.
