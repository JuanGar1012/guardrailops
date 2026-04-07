/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#07111b",
        mist: "#d8e5ef",
        storm: "#0e2235",
        signal: "#4ade80",
        alert: "#f59e0b",
        danger: "#ef4444",
        steel: "#5e768d",
      },
      boxShadow: {
        panel: "0 20px 60px rgba(6, 18, 28, 0.18)",
      },
      fontFamily: {
        heading: ['"Bahnschrift"', '"Segoe UI Semibold"', "sans-serif"],
        body: ['"Aptos"', '"Segoe UI"', "sans-serif"],
        mono: ['"Cascadia Code"', '"Consolas"', "monospace"],
      },
    },
  },
  plugins: [],
};

