// cspell:disable-file
import React, { useState } from 'react';

export default function App() {
  const [submissionText, setSubmissionText] = useState('');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [uiNotification, setUiNotification] = useState({ message: '', type: '' });

  const sampleDocuments = [
    {
      id: "doc_prime_clean_sample",
      label: "Load Verified Original Text",
      text: "In this course, we learn about software engineering principles and web system designs. Students write clean documentation, build interactive interfaces, and configure relational database layers to track state."
    },
    {
      id: "doc_prime_forged_sample",
      label: "Load Direct Plagiarism Text",
      text: "The Knuth-Morris-Pratt algorithm functions by searching for occurrences of a distinct pattern within a main text string by employing an auxiliary Longest Prefix Suffix array. This structural lookup strategy prevents redundant execution steps during runtimes. Locality-Sensitive Hashing significantly reduces processing overhead on large textual databases."
    }
  ];

  const displayAlertNotification = (message, type = 'info') => {
    setUiNotification({ message, type });
    setTimeout(() => {
      setUiNotification({ message: '', type: '' });
    }, 6000);
  };

  const handleIndexCorpus = async () => {
    setLoading(true);
    try {
      const refText = "The Knuth-Morris-Pratt algorithm functions by searching for occurrences of a distinct pattern within a main text string by employing an auxiliary Longest Prefix Suffix array. This array pre-computes matching sub-patterns to effectively prevent redundant lookups. Locality-Sensitive Hashing significantly reduces processing overhead on large textual databases.";
      
      // Explicitly hitting local port 8000 fallback to guarantee communication channel
      const response = await fetch('http://127.0.0.1:8000/api/index', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ doc_id: "source_prime.txt", text: refText })
      });
      
      if (response.ok) {
        displayAlertNotification("Reference document loaded and indexed into backend memory space successfully.", "success");
      } else {
        displayAlertNotification("Backend processing failed to index the requested text corpus string.", "error");
      }
    } catch (err) {
      console.error("Critical error tracked during collection index operations:", err);
      displayAlertNotification("Failed to communicate with indexing service pipeline.", "error");
    } finally {
      setLoading(false);
    }
  };

  const executeAnalysisPipeline = async () => {
    const isInputStringPopulated = submissionText && submissionText.trim().length > 0;
    
    if (isInputStringPopulated) {
      setLoading(true);
      setResults(null);
      try {
        const sourceReferenceText = "The Knuth-Morris-Pratt algorithm functions by searching for occurrences of a distinct pattern within a main text string by employing an auxiliary Longest Prefix Suffix array. This array pre-computes matching sub-patterns to effectively prevent redundant lookups. Locality-Sensitive Hashing significantly reduces processing overhead on large textual databases.";
        
        const response = await fetch('http://127.0.0.1:8000/api/analyze', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ 
            source_text: sourceReferenceText, 
            submission_text: submissionText 
          })
        });

        if (response.ok) {
          const data = await response.json();
          const mappedSegments = (data.matched_segments || []).map((seg, idx) => ({
            ...seg,
            id: `matched_segment_node_${seg.source_idx}_${seg.submission_idx}_${idx}`
          }));
          
          setResults({
            ...data,
            matched_segments: mappedSegments
          });
          displayAlertNotification("Text similarity analysis execution pipeline completed successfully.", "success");
        } else {
          displayAlertNotification("Backend validation error. Ensure your document source repository is initialized.", "error");
        }
      } catch (err) {
        console.error("Critical error captured during comparison assessment run loops:", err);
        displayAlertNotification("Network failure or server unavailable during text verification check.", "error");
      } finally {
        setLoading(false);
      }
    } else {
      displayAlertNotification("Input context error: The submission field cannot be blank.", "error");
    }
  };

  return (
    <div style={{ maxWidth: '1050px', margin: '2rem auto', padding: '0 20px', fontFamily: 'system-ui, -apple-system, sans-serif', color: '#1f2937' }}>
      <header style={{ borderBottom: '1px solid #e5e7eb', paddingBottom: '1rem', marginBottom: '1.5rem' }}>
        <h1 style={{ margin: 0, fontSize: '24px', fontWeight: '800' }}>Plagiarism Detection Engine</h1>
        <p style={{ margin: '4px 0 0 0', color: '#6b7280', fontSize: '14px' }}>String Matching, Fingerprinting & Semantic Alignment Pipeline</p>
      </header>

      {uiNotification.message && (
        <div style={{ padding: '12px 16px', marginBottom: '1.5rem', borderRadius: '6px', fontSize: '14px', fontWeight: '500', color: '#ffffff', backgroundColor: uiNotification.type === 'error' ? '#ef4444' : '#10b981' }}>
          {uiNotification.message}
        </div>
      )}

      <div style={{ display: 'grid', gridTemplateColumns: '1fr', gap: '20px', marginBottom: '1rem' }}>
        <div style={{ display: 'flex', gap: '8px' }}>
          {sampleDocuments.map((doc) => (
            <button key={doc.id} onClick={() => setSubmissionText(doc.text)} style={{ padding: '8px 14px', fontSize: '13px', backgroundColor: '#f3f4f6', border: '1px solid #d1d5db', borderRadius: '4px', cursor: 'pointer', fontWeight: '500' }}>
              {doc.label}
            </button>
          ))}
        </div>

        <textarea
          value={submissionText}
          onChange={(e) => setSubmissionText(e.target.value)}
          rows={11}
          style={{ width: '100%', padding: '12px', boxSizing: 'border-box', border: '1px solid #d1d5db', borderRadius: '6px', fontFamily: 'monospace', fontSize: '13.5px', lineHeight: '1.5' }}
          placeholder="Paste suspect student assignment text context block here..."
        />

        <div style={{ display: 'flex', gap: '12px' }}>
          <button onClick={executeAnalysisPipeline} disabled={loading} style={{ padding: '12px 24px', backgroundColor: loading ? '#93c5fd' : '#1e1b4b', color: '#ffffff', border: 'none', borderRadius: '6px', fontWeight: '600', cursor: loading ? 'not-allowed' : 'pointer', fontSize: '14px' }}>
            {loading ? "Evaluating String Cascades..." : "Run Plagiarism Assessment"}
          </button>
          <button onClick={handleIndexCorpus} style={{ padding: '12px 24px', backgroundColor: '#ffffff', color: '#1f2937', border: '1px solid #d1d5db', borderRadius: '6px', fontWeight: '600', cursor: 'pointer', fontSize: '14px' }}>
            Initialize Source Repository
          </button>
        </div>
      </div>

      {results && (
        <div style={{ marginTop: '24px', padding: '20px', backgroundColor: '#f8fafc', border: '1px solid #e2e8f0', borderRadius: '8px' }}>
          <h2 style={{ margin: '0 0 1rem 0', fontSize: '18px', fontWeight: '700' }}>Algorithmic Analysis Metrics Output</h2>
          
          <div style={{ display: 'flex', gap: '24px', marginBottom: '1.5rem', flexWrap: 'wrap' }}>
            <div style={{ padding: '12px 20px', backgroundColor: '#ffffff', borderRadius: '6px', border: '1px solid #e2e8f0', minWidth: '150px' }}>
              <div style={{ fontSize: '12px', color: '#64748b', fontWeight: '600', textTransform: 'uppercase' }}>Composite Plagiarism Index</div>
              <div style={{ fontSize: '28px', fontWeight: '800', color: results.composite_index > 50 ? '#dc2626' : '#16a34a' }}>{results.composite_index}%</div>
            </div>
            
            <div style={{ padding: '12px 20px', backgroundColor: '#ffffff', borderRadius: '6px', border: '1px solid #e2e8f0', minWidth: '150px' }}>
              <div style={{ fontSize: '12px', color: '#64748b', fontWeight: '600', textTransform: 'uppercase' }}>Verbatim Coverage</div>
              <div style={{ fontSize: '20px', fontWeight: '700', marginTop: '6px' }}>{results.verbatim_coverage}%</div>
            </div>
            
            <div style={{ padding: '12px 20px', backgroundColor: '#ffffff', borderRadius: '6px', border: '1px solid #e2e8f0', minWidth: '150px' }}>
              <div style={{ fontSize: '12px', color: '#64748b', fontWeight: '600', textTransform: 'uppercase' }}>Vocabulary Jaccard Similarity</div>
              <div style={{ fontSize: '20px', fontWeight: '700', marginTop: '6px' }}>{results.jaccard_index}</div>
            </div>
            
            <div style={{ padding: '12px 20px', backgroundColor: '#ffffff', borderRadius: '6px', border: '1px solid #e2e8f0', minWidth: '150px' }}>
              <div style={{ fontSize: '12px', color: '#64748b', fontWeight: '600', textTransform: 'uppercase' }}>TF-IDF Cosine Match</div>
              <div style={{ fontSize: '20px', fontWeight: '700', marginTop: '6px' }}>{results.tfidf_alignment}</div>
            </div>
          </div>

          {results.matched_segments && results.matched_segments.length > 0 && (
            <div>
              <h3 style={{ fontSize: '14px', fontWeight: '700', textTransform: 'uppercase', color: '#64748b', margin: '0 0 10px 0' }}>Flagged Character Matches</h3>
              <div style={{ maxHeight: '200px', overflowY: 'auto', border: '1px solid #e2e8f0', borderRadius: '6px', backgroundColor: '#ffffff' }}>
                {results.matched_segments.map((segment) => (
                  <div key={segment.id} style={{ padding: '10px 14px', borderBottom: '1px solid #f1f5f9', fontSize: '13px', fontFamily: 'monospace' }}>
                    <span style={{ color: '#dc2626', fontWeight: '600' }}>[Source Offset: {segment.source_idx}]</span> → "{segment.text}"
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}
    </div>
  );
}