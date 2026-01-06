import { useState } from "react";
import { askQuestion } from "./api";
import "./App.css";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAsk = async () => {
    setLoading(true);
    const res = await askQuestion(question);
    setAnswer(res.answer);
    setLoading(false);
  };

  return (
    <div className="container">
      <h1>📄 PDF Search Assistant</h1>

      <textarea
        placeholder="Ask something from your PDFs..."
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
      />

      <button onClick={handleAsk}>Ask</button>

      {loading && <p>Thinking...</p>}

      {answer && (
        <div className="answer">
          <strong>Answer:</strong>
          <p>{answer}</p>
        </div>
      )}
    </div>
  );
}

export default App;
