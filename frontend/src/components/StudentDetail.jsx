import { useEffect, useState } from "react";
import { useParams, Link } from "react-router-dom";
import api from "../services/api";

function StudentDetail() {
    const { admission_no } = useParams();
    const [student, setStudent] = useState(null);

    useEffect(() => {
        const fetchStudent = async () => {
            try {
                const response = await api.get(`students/${admission_no}/`);
                setStudent(response.data);
            } catch (error) {
                console.error("Error fetching student:", error);
            }
        };

        fetchStudent();
    }, [admission_no]);

    if (!student) {
        return <h2>Loading...</h2>;
    }

    return (
        <div style={{ padding: "20px" }}>
            <Link to="/">← Back to Students</Link>

            <h1>{student.name}</h1>

            <p><strong>Admission No:</strong> {student.admission_no}</p>
            <p><strong>Class:</strong> {student.class}</p>
            <p><strong>Section:</strong> {student.section}</p>
            <p><strong>Date of Birth:</strong> {student.dob}</p>

            <h2>Marks</h2>

            <table border="1" cellPadding="8" style={{ borderCollapse: "collapse" }}>
                <thead>
                    <tr>
                        <th>Subject</th>
                        <th>Marks</th>
                    </tr>
                </thead>

                <tbody>
                    {student.marks.map((mark) => (
                        <tr key={mark.subject}>
                            <td>{mark.subject}</td>
                            <td>{mark.marks === null ? "Absent" : mark.marks}</td>
                        </tr>
                    ))}
                </tbody>
            </table>

            <h3>Total: {student.total}</h3>
            <h3>Average: {student.average}</h3>
        </div>
    );
}

export default StudentDetail;