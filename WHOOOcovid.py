import pandas as pd
import plotly.graph_objects as go

asd = pd.read_csv("LESSONS\\WHO-COVID-19-global-data.csv")
print(asd.head())


asd.info()

asd["DateReported"] = pd.to_datetime(asd["DateReported"], format = "mixed")
print(asd.info())

sdf = input("Enter a country")
country = asd[asd["Country"] == sdf].copy()

country = country.sort_values("DateReported")
country.set_index("DateReported", inplace = True)
fig1 = go.Figure()
fig1.add_trace(go.Scatter(x = country.index, y = country["Cumulative_cases"]))
fig1.update_layout(title ="Covid csv1")
fig1.write_html("Fig1.html", auto_open = True)

fig2 = go.Figure()
fig2.add_trace(go.Scatter(x = country.index, y = country["Cumulative_deaths"]))
fig2.update_layout(title = "Covid csv2")
fig2.write_html("Fig2.html", auto_open = True)

fig3 = go.Figure()
fig3.add_trace(go.Scatter(x = country.index, y = country["New_cases"], name = "New cases"))
fig3.add_trace(go.Scatter(x = country.index, y = country["New_deaths"], name = "New deaths"))
fig3.update_layout(title = "Covid csv3", legend_title = "Categories")
fig3.write_html("Fig3.html", auto_open = True)




