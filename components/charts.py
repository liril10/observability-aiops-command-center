def style_chart(fig, height=350):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111e32",
        plot_bgcolor="#111e32",
        font=dict(color="#dbeafe", family="Inter"),
        height=height,
        margin=dict(l=20, r=20, t=35, b=80),
        dragmode=False,
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            orientation="h",
            yanchor="top",
            y=-0.2,
            x=0,
            title_text="",
            font=dict(color="#cbd5e1")
        )
    )
    fig.update_xaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59",
        fixedrange=True
    )
    fig.update_yaxes(
        gridcolor="#263b59",
        zerolinecolor="#263b59",
        fixedrange=True
    )
    return fig