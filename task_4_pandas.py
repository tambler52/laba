import pandas as pd
import plotly.express as px

df = pd.read_csv("exams.csv")

print(df.head())
print(df.info())
print(df.describe())
print(df.isna().sum())

scores = ["math score", "reading score", "writing score"]
for col in scores:
    df[col] = df[col].fillna(df[col].median())

cats = ["gender", "race/ethnicity", "parental level of education", "lunch", "test preparation course"]
for col in cats:
    df[col] = df[col].fillna(df[col].mode()[0])

print(df.duplicated().sum())
df = df.drop_duplicates()

print(df[scores].corr())

df["avg_score"] = (df["math score"] + df["reading score"] + df["writing score"]) / 3

df["parental level of education"] = df["parental level of education"].replace({
    "some high school": "Неполное среднее",
    "high school": "Среднее",
    "some college": "Неполное высшее",
    "associate's degree": "Среднее спец.",
    "bachelor's degree": "Бакалавриат",
    "master's degree": "Магистратура",
})
df["test preparation course"] = df["test preparation course"].replace({
    "none": "Без курса",
    "completed": "Пройден",
})
df["lunch"] = df["lunch"].replace({
    "standard": "Стандартный",
    "free/reduced": "Льготный",
})
df["gender"] = df["gender"].replace({
    "female": "Ж",
    "male": "М",
})

grouped = df.groupby("parental level of education", as_index=False)["avg_score"].agg(["count", "mean", "median"])
print(grouped)

pivot = pd.pivot_table(
    df,
    values="avg_score",
    index="parental level of education",
    columns="test preparation course",
    aggfunc="mean",
    fill_value=0,
)
print(pivot)

top5 = df[df["lunch"] == "Стандартный"].sort_values("avg_score", ascending=False).head(5)
print(top5[["gender", "parental level of education", "test preparation course", "avg_score"]])

tpl = "plotly_white"
pivot_df = pivot.reset_index()

fig1 = px.bar(
    pivot_df,
    x="parental level of education",
    y=["Без курса", "Пройден"],
    barmode="group",
    text_auto=".2f",
    title="Средний балл по образованию родителей и курсам",
    labels={
        "parental level of education": "Образование родителей",
        "value": "Средний балл",
        "test preparation course": "Курс подготовки",
    },
    template=tpl,
)
fig1.show()

fig2 = px.box(
    df,
    x="test preparation course",
    y="avg_score",
    title="Распределение среднего балла по курсам",
    labels={"test preparation course": "Курс подготовки", "avg_score": "Средний балл"},
    template=tpl,
)
fig2.show()

fig3 = px.scatter(
    df,
    x="reading score",
    y="writing score",
    trendline="ols",
    title="Зависимость оценки за письмо от оценки за чтение",
    labels={"reading score": "Чтение", "writing score": "Письмо"},
    template=tpl,
)
fig3.show()

fig4 = px.imshow(
    pivot,
    text_auto=".2f",
    aspect="auto",
    title="Средний балл: образование родителей и курсы",
    labels={"x": "Курс подготовки", "y": "Образование родителей", "color": "Средний балл"},
    template=tpl,
)
fig4.show()