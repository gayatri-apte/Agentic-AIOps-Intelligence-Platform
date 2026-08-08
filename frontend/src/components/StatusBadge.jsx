function StatusBadge({ status }) {

    const color =
        status === "OK"
            ? "green"
            : "red";

    return (

        <span
            style={{
                background: color,
                color: "white",
                padding: "6px 12px",
                borderRadius: "8px"
            }}
        >
            {status}
        </span>

    );
}

export default StatusBadge;