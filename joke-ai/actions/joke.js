import axios from 'axios';

export default async function joke() {
  const res = await axios.get('https://official-joke-api.appspot.com/random_joke');
  const { setup, punchline } = res.data;
  console.log(`😂 Here's a joke:\n${setup} — ${punchline}`);
}
