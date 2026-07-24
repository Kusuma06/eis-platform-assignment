import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../services/api";

function StudentList() {
    const [students, setStudents] = useState([]);
    const [search, setSearch] = useState("");

    const fetchStudents = async (searchText = "") => {
        try {
            const url = searchText
                ? `students/?search=${searchText}`
                : "students/";

            const response = await api.get(url);
            setStudents(response.data);
        } catch (error) {
            console.error("Error fetching students:", error);
        }
    };

    useEffect(() => {
        fetchStudents();
    }, []);

    const handleSearch = (e) => {
        const value = e.target.value;
        setSearch(value);
        fetchStudents(value);
    };

    return (
        <div style={{ padding: "20px" }}>
            <h1>Students</h1>
            <Link to="/summary">View Summary</Link>

            <br />
            <br />
            <input
                type="text"
                placeholder="Search student..."
                value={search}
                onChange={handleSearch}
                style={{
                    padding: "8px",
                    width: "300px",
                    marginBottom: "20px",
                }}
            />

            <table border="1" cellPadding="8" style={{ borderCollapse: "collapse" }}>
                <thead>
                    <tr>
                        <th>Admission No</th>
                        <th>Name</th>
                        <th>Class</th>
                        <th>Section</th>
                        <th>DOB</th>
                        <th>Average</th>
                    </tr>
                </thead>

                <tbody>
                    {students.map((student) => (
                        <tr key={student.admission_no}>
                            <td>
                                <Link to={`/students/${student.admission_no}`}>
                                    {student.admission_no}
                                </Link>
                            </td>
                            <td>{student.name}</td>
                            <td>{student.class}</td>
                            <td>{student.section}</td>
                            <td>{student.dob}</td>
                            <td>{student.average}</td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    );
}

export default StudentList;