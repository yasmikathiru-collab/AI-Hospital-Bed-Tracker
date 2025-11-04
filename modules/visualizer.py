import plotly.express as px

def plot_availability(df):
    fig = px.bar(
        df,
        x="Department",
        y="Available Beds",
        color="Department",
        title="🟩 Available Beds by Department",
        text_auto=True
    )
    fig.update_layout(showlegend=False)
    return fig

def plot_occupancy_pie(df):
    fig = px.pie(
        df,
        names="Department",
        values="Occupied Beds",
        title="🟥 Occupied Beds Distribution"
    )
    return fig
