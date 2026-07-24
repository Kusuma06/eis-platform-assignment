import { Routes, Route } from "react-router-dom";
import StudentList from "./components/StudentList";
import StudentDetail from "./components/StudentDetail";
import Summary from "./components/Summary";

function App() {
  return (
    <Routes>
      <Route path="/" element={<StudentList />} />
      <Route path="/students/:admission_no" element={<StudentDetail />} />
      <Route path="/summary" element={<Summary />} />
    </Routes>
  );
}

export default App;