import dotenv from 'dotenv';
import axios from 'axios';
import search from './actions/search.js';
import joke from './actions/joke.js';
import log from './actions/log.js';

dotenv.config();
// const openai = new OpenAI({ apiKey: process.env.OPENAI_API_KEY });

async function getIntent(userInput) {
    const prompt = `You are an agent. Decide what to do with the input:
    Input: "${userInput}"
    Choose one action: "search", "joke", or "log" and give a short reason.
    Return only JSON like: {"action":"joke", "reason":"User wants something funny"}.
    Respond with ONLY the JSON object. Do not explain.`;
    
      const res = await axios.post('http://localhost:11434/api/generate', {
        model: 'mistral',
        prompt,
        stream: false,
      });
    
      const raw = res.data.response;
      const jsonMatch = raw.match(/\{[^}]+\}/);
      if (jsonMatch) {
        return JSON.parse(jsonMatch[0]);
      } else {
        console.warn("⚠️ Could not parse JSON. Response was:", raw);
        return { action: 'log', reason: 'fallback due to parsing issue' };
      }
}

async function main() {
  const userInput = process.argv.slice(2).join(' ');
  if (!userInput) {
    console.log('Please enter a user query.');
    return;
  }

  const { action, reason } = await getIntent(userInput);
  console.log(`🧠 Agent decided to perform: ${action} → Reason: ${reason}`);

  switch (action) {
    case 'search':
      await search(userInput);
      break;
    case 'joke':
      await joke();
      break;
    case 'log':
      await log(userInput);
      break;
    default:
      console.log("Unknown action");
  }
}

main();
