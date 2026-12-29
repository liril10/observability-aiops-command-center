def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111e32",
        plot_bgcolor="#111e32",
        font=dict(color="#dbeafe", family="Arial, sans-serif"),
        height=height,
        margin=dict(l=20, r=20, t=75, b=20),
        dragmode=False,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            orientation="h",
            yanchor="bottom",
            y=1.02,
            x=0,
            title_text="",
            font=dict(color="#cbd5e1")
        )
    )
    fig.update_xaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59",
        fixedrange=True,
        automargin=True
    )
    fig.update_yaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59",
        fixedrange=True
    )
    fig.for_each_yaxis(
        lambda axis: axis.update(title_text="")
        if axis.title.text == "value" else None
    )
    return fig