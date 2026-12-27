import streamlit as st

from services.state import get_services


def render():
    services = get_services()

    st.header("Application & Platform Health")
    st.caption("Illustrative service availability indicators")

    for _, row in services.iterrows():

        st.write(f"**{row['Service']}** — {row['Health']}")

        st.progress(
            float(row["Availability (%)"]) / 100
        )

        st.caption(
            f"Availability: {row['Availability (%)']}%"
        )

    st.subheader("Service Health Register")

    st.dataframe(
        services,
        use_container_width=True,
        hide_index=True
    )
