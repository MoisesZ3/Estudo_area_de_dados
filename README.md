# 🚀 Projeto Lakehouse Estilo Microsoft Fabric — Tutorial Completo

Este guia ensina a montar, do zero, um projeto local que **imita o Lakehouse do Microsoft Fabric**: estrutura de pastas **Files** (não gerenciada) e **Tables** (tabelas **Delta**), leitura de **Excel/CSV/JSON/XML/Parquet** e **conversão para Delta**.

---

## 📂 1) Estrutura de Pastas "Igual ao Fabric"
Crie as pastas abaixo para refletir fielmente o **Lakehouse Explorer**.

```text
seu_projeto/
├─ lakehouse/
│  ├─ Files/          # Área não gerenciada (qualquer arquivo)
│  │  ├─ landing/
│  │  └─ raw/
│  └─ Tables/         # Área gerenciada (tabelas Delta)
│     └─ dbo/
├─ notebooks/         # Seus notebooks (.ipynb)
└─ src/               # Scripts de automação
   └─ fabric_like/

📦 2) Instalação de DependênciasExecute no terminal para garantir suporte a todos os formatos de I/O do Pandas:Bashpip install --upgrade pip setuptools wheel
pip install pandas openpyxl pyarrow lxml deltalake
# Opcionais para formatos específicos
pip install pyxlsb odfpy fastparquet

📥 3) Ingestão: Colocando arquivos em FilesMova seus arquivos para lakehouse/Files/raw/. O sistema está pronto para ler:Book.xlsx (Excel)dados.csv (CSV)dados.json (JSON)dados.xml (XML)dados.parquet (Parquet)🧪 4) Leitura de Dados (Notebook)No diretório notebooks/, utilize o os.path para navegar entre as pastas:Exemplos Rápidos:Pythonimport pandas as pd
import os

# Exemplo Excel
path = os.path.join("..", "lakehouse", "Files", "raw", "Book.xlsx")
df = pd.read_excel(path)

# Exemplo XML
path_xml = os.path.join("..", "lakehouse", "Files", "raw", "dados.xml")
df_xml = pd.read_xml(path_xml)

💎 5) Conversão para Delta (Área Tables)Esta é a etapa que transforma arquivos comuns em tabelas do Lakehouse.Via deltalake (Leve e Rápido)Pythonfrom deltalake import write_deltalake
import os

table_dir = os.path.join("..", "lakehouse", "Tables", "dbo", "Book")
write_deltalake(table_dir, df, mode="overwrite")
Via PySpark (Escalabilidade Fabric)Python# Configuração para habilitar o suporte Delta no Spark local
sdf.write.format("delta").mode("overwrite").save(table_dir)

⚙️ 6) Script de BootstrapO arquivo src/fabric_like/bootstrap_lakehouse.py automatiza a criação do ambiente inicial, gerando dados de semente e convertendo-os automaticamente para Delta, priorizando o Spark se estiver disponível.Para rodar:Bashpython ./src/fabric_like/bootstrap_lakehouse.py

🔍 7) Resumo de CompatibilidadeFormatoBiblioteca NecessáriaUso no FabricExcelopenpyxl / pyxlsbSuportado em FilesCSV/JSONNativo (Pandas)Comum em Landing ZonesXMLlxmlSuportado via Pandas/SparkDeltadeltalake / pysparkPadrão Ouro em Tables⚠️ Problemas ComunsCaminhos Relativos: Certifique-se de que o Notebook está rodando com o diretório de trabalho correto (os.getcwd()).Engines Faltantes: Se o erro for ImportError, verifique se instalou openpyxl (Excel) ou pyarrow (Parquet).
