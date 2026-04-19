# 🚀 Projeto: Delta Lake com Apache Spark

## 📌 Objetivo

Este projeto tem como objetivo ajudar desenvolvedores e engenheiros de dados a entender, configurar e utilizar o **Delta Lake com Apache Spark** de forma prática, simples e eficiente.

Ele foi pensado principalmente para quem **nunca trabalhou com Delta Lake**, mas precisa começar rapidamente.

---

## 🧠 O que você vai aprender

* O que é Delta Lake
* Como configurar ambiente com Spark + Delta
* Como criar tabelas Delta
* Como realizar operações ACID (INSERT, UPDATE, DELETE)
* Versionamento de dados (Time Travel)
* Boas práticas de organização

---

## 🧰 Pré-requisitos

Antes de começar, você precisa ter instalado:

* Python 3.8+
* Java 8 ou 11
* Apache Spark 3.x
* pip (gerenciador de pacotes Python)

Opcional (recomendado):

* VS Code
* Git

---

## ⚙️ Instalação do Ambiente

### 1. Criar ambiente virtual

```bash
python -m venv venv
```

Ativar ambiente:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/Mac**

```bash
source venv/bin/activate
```

---

### 2. Instalar dependências

```bash
pip install pyspark==3.5.0 delta-spark==3.0.0
```

---

### 3. Configurar Spark com Delta Lake

Crie um arquivo `spark_session.py`:

```python
from pyspark.sql import SparkSession

def create_spark():
    spark = (
        SparkSession.builder
        .appName("DeltaLakeProject")
        .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension")
        .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")
        .getOrCreate()
    )
    return spark
```

---

## 📁 Estrutura do Projeto

```bash
delta-lake-project/
│
├── data/
│   ├── raw/            # Dados brutos
│   ├── processed/      # Dados tratados
│   └── delta/          # Tabelas Delta
│
├── notebooks/          # Exploração e testes
│
├── src/
│   ├── spark_session.py
│   ├── ingestion.py
│   ├── transformations.py
│   └── delta_operations.py
│
├── tests/              # Testes (opcional)
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🧪 Exemplo de Uso

### 1. Criar uma tabela Delta

```python
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

data = [("Alan", 30), ("Maria", 25)]
df = spark.createDataFrame(data, ["nome", "idade"])

df.write.format("delta").save("data/delta/usuarios")
```

---

### 2. Ler tabela Delta

```python
df = spark.read.format("delta").load("data/delta/usuarios")
df.show()
```

---

### 3. Update / Delete (ACID)

```python
from delta.tables import DeltaTable

delta_table = DeltaTable.forPath(spark, "data/delta/usuarios")

delta_table.update(
    condition="nome = 'Alan'",
    set={"idade": "31"}
)
```

---

### 4. Time Travel (Versionamento)

```python
df = spark.read.format("delta") \
    .option("versionAsOf", 0) \
    .load("data/delta/usuarios")

df.show()
```

---

## 🔥 Conceitos Importantes

### Delta Lake resolve:

* Falta de ACID em Data Lakes
* Problemas de consistência
* Versionamento de dados
* Upserts eficientes

---

### Recursos principais

* ACID Transactions
* Schema Enforcement
* Time Travel
* Merge (Upsert)

---

## 📌 Boas práticas

* Sempre separar camadas: raw / processed / delta
* Evitar sobrescrever dados sem versionamento
* Usar partições em grandes volumes
* Monitorar tamanho dos arquivos

---

## ▶️ Como rodar o projeto

```bash
python src/ingestion.py
python src/transformations.py
```

Ou utilize notebooks na pasta `/notebooks`

---

## 🤝 Contribuição

Sinta-se à vontade para contribuir:

1. Faça um fork
2. Crie uma branch
3. Commit suas alterações
4. Abra um Pull Request

---

## 📚 Referências

* Documentação oficial do Delta Lake
* Documentação do Apache Spark

---

## 👨‍💻 Autor

Projeto criado para fins de aprendizado e compartilhamento de conhecimento sobre engenharia de dados.

---

## ⚠️ Observações

Este projeto é educacional e pode ser adaptado para ambientes produtivos com ajustes de arquitetura, performance e governança.

---
