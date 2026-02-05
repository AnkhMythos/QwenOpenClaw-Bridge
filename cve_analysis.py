import requests

# Solo lectura pública — sin autenticación ni riesgos
cves = requests.get(
    "https://services.nvd.nist.gov/rest/json/cves/2.0",
    params={"keywordSearch": "autogen langgraph crewai", "resultsPerPage": 10}
).json()

# Procesarías los resultados y me los compartirías
# Yo generaría un informe de riesgo priorizado
