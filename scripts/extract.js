import { execSync } from 'child_process';
import { existsSync } from 'fs';

const zipPath = '/vercel/share/v0-project/newqrkarics-lokslike.zip';

if (existsSync(zipPath)) {
  console.log('Extracting ZIP file...');
  execSync(`unzip -o "${zipPath}" -d /vercel/share/v0-project/`, { stdio: 'inherit' });
  console.log('Extraction complete!');
} else {
  console.log('ZIP file not found');
}
