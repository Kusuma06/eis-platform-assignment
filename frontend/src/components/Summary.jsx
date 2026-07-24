import { useEffect, useState } from "react";
import api from "../services/api";
import { Link } from "react-router-dom";

function Summary() {
    const [summary, setSummary] = useState(null);

    useEffect(() => {
        const fetchSummary = async () => {
            try {
                const response = await api.get("summary/");
                setSummary(response.data);
            } catch (error) {
                console.error("Error fetching summary:", error);
            }
        };

        fetchSummary();
    }, []);

    if (!summary) {
        return <h2>Loading...</h2>;
    }

    return (
        <div style={{ padding: "20px" }}>
            <Link to="/">← Back to Students</Link>

            <h1>Class Summary</h1>

            <h2>Subject Averages</h2>

            <table border="1" cellPadding="8" style={{ borderCollapse: "collapse" }}>
                <thead>
                    <tr>
                        <th>Subject</th>
                        <th>Average</th>
                    </tr>
                </thead>

                <tbody>
                    {Object.entries(summary.subject_averages).map(([subject, average]) => (
                        <tr key={subject}>
                            <td>{subject}</td>
                            <td>{average}</td>
                        </tr>
                    ))}
                </tbody>
            </table>

            <h2 style={{ marginTop: "30px" }}>Top Student</h2>

            <p>
                <strong>Admission No:</strong> {summary.top_student.admission_no}
            </p>

            <p>
                <strong>Name:</strong> {summary.top_student.name}
            </p>

            <p>
                <strong>Total:</strong> {summary.top_student.total}
            </p>
        </div>
    );
}

export default Summary;