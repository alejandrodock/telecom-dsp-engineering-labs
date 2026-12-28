import React, { useState, useEffect } from 'react';

const Results = ({ codes, entropy, avgLength, efficiency, numSymbols }) => {
  const [isEntropyModalOpen, setIsEntropyModalOpen] = useState(false);
  const [isTopSymbolsModalOpen, setIsTopSymbolsModalOpen] = useState(false);
  const [topSymbolsInfo, setTopSymbolsInfo] = useState({ symbols: [], sumOfProbs: 0, bits: 0 });

  useEffect(() => {
    if (entropy >= 3 && entropy <= 5) setIsEntropyModalOpen(true);
  }, [entropy]);

  const sortedByCodeLength = [...codes].sort((a, b) => a.code.length - b.code.length);

  useEffect(() => {
    if (sortedByCodeLength.length > 1) {
      const topTwo = sortedByCodeLength.slice(0, 2);
      const sumOfProbs = topTwo.reduce((sum, c) => sum + c.prob, 0);
      const bitsOfTopTwo = topTwo.reduce((sum, c) => sum + c.code.length, 0);
      setTopSymbolsInfo({ symbols: topTwo.map((c) => c.name), sumOfProbs: sumOfProbs.toFixed(3), bits: bitsOfTopTwo });
      setIsTopSymbolsModalOpen(true);
    }
  }, [codes]);

  const hMax = Math.log2(numSymbols);
  const redundancy = hMax - entropy;
  const redundancyPercentage = (redundancy / hMax) * 100;

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4 text-gray-700">Codeword Table</h2>
      <table className="w-full border-collapse border border-gray-300 mb-6">
        <thead>
          <tr className="bg-gray-100">
            <th className="border p-3">Symbol</th>
            <th className="border p-3">Probability</th>
            <th className="border p-3">Huffman Code</th>
          </tr>
        </thead>
        <tbody>
          {codes.map((code, index) => {
            const prob = parseFloat(code.prob);
            return (
              <tr key={index}>
                <td className="border p-3">{code.name}</td>
                <td className="border p-3">{isNaN(prob) ? '0.000' : prob.toFixed(3)}</td>
                <td className="border p-3 font-mono">{code.code}</td>
              </tr>
            );
          })}
        </tbody>
      </table>

      <h2 className="text-xl font-semibold mb-4 text-gray-700">Sorted by Codeword Length</h2>
      <table className="w-full border-collapse border border-gray-300 mb-6">
        <thead>
          <tr className="bg-gray-100">
            <th className="border p-3">Symbol</th>
            <th className="border p-3">Probability</th>
            <th className="border p-3">Huffman Code</th>
          </tr>
        </thead>
        <tbody>
          {sortedByCodeLength.map((code, index) => {
            const prob = parseFloat(code.prob);
            return (
              <tr key={index}>
                <td className="border p-3">{code.name}</td>
                <td className="border p-3">{isNaN(prob) ? '0.000' : prob.toFixed(3)}</td>
                <td className="border p-3 font-mono">{code.code}</td>
              </tr>
            );
          })}
        </tbody>
      </table>

      <div className="space-y-4">
        <div>
          <label className="block text-gray-700 font-semibold">Source Entropy (H):</label>
          <input type="text" value={`${entropy.toFixed(3)} bits/symbol`} readOnly className="w-full p-3 border rounded-lg bg-gray-100 text-gray-700" />
        </div>
        <div>
          <label className="block text-gray-700 font-semibold">Average Code Length (L):</label>
          <input type="text" value={`${avgLength.toFixed(3)} bits/symbol`} readOnly className="w-full p-3 border rounded-lg bg-gray-100 text-gray-700" />
        </div>
        <div>
          <label className="block text-gray-700 font-semibold">Coding Efficiency (η):</label>
          <input type="text" value={`${(efficiency * 100).toFixed(2)}%`} readOnly className="w-full p-3 border rounded-lg bg-gray-100 text-gray-700" />
        </div>
        <div>
          <label className="block text-gray-700 font-semibold">Redundancy (R):</label>
          <input type="text" value={`R = ${redundancyPercentage.toFixed(1)}%`} readOnly className="w-full p-3 border rounded-lg bg-gray-100 text-gray-700" />
          <div className="mt-2 text-gray-600 text-sm">
            <p>
              R% = (H<sub>MAX</sub> − H) / H<sub>MAX</sub> = ({hMax.toFixed(3)} − {entropy.toFixed(3)}) / {hMax.toFixed(3)} × 100 = <strong>{redundancyPercentage.toFixed(1)}%</strong>
            </p>
            <p>Where H<sub>MAX</sub> = log<sub>2</sub>({numSymbols}) = {hMax.toFixed(3)}</p>
          </div>
        </div>
      </div>

      {isEntropyModalOpen && (
        <div className="fixed inset-0 flex items-center justify-center bg-black bg-opacity-50 z-50">
          <div className="bg-white rounded-lg shadow-lg p-6 max-w-sm w-full">
            <h3 className="text-lg font-semibold text-gray-800 mb-4">Entropy Summary</h3>
            <p className="text-gray-600 mb-4">Source entropy lies within [3, 5] bits/symbol (H = {entropy.toFixed(3)}).</p>
            <button onClick={() => setIsEntropyModalOpen(false)} className="w-full bg-blue-600 text-white p-3 rounded-lg hover:bg-blue-700 transition duration-300">Close</button>
          </div>
        </div>
      )}

      {isTopSymbolsModalOpen && (
        <div className="fixed inset-0 flex items-center justify-center bg-black bg-opacity-50 z-50">
          <div className="bg-white rounded-lg shadow-lg p-6 max-w-sm w-full">
            <h3 className="text-lg font-semibold text-gray-800 mb-4">Shortest Codeword Symbols</h3>
            <p className="text-gray-600 mb-4">
              Top two symbols: {topSymbolsInfo.symbols[0]} and {topSymbolsInfo.symbols[1]}.<br />
              Combined probability: {topSymbolsInfo.sumOfProbs}<br />
              Combined codeword bits: {topSymbolsInfo.bits}
            </p>
            <button onClick={() => setIsTopSymbolsModalOpen(false)} className="w-full bg-blue-600 text-white p-3 rounded-lg hover:bg-blue-700 transition duration-300">Close</button>
          </div>
        </div>
      )}
    </div>
  );
};

export default Results;
