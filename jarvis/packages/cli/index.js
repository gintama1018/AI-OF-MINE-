#!/usr/bin/env node

/**
 * JARVIS CLI Tool
 * For plugin development, testing, and deployment
 */

const fs = require('fs');
const path = require('path');
const { program } = require('commander');
const chalk = require('chalk');
const inquirer = require('inquirer');
const { execSync } = require('child_process');

// ============================================================================
// Plugin Scaffolding
// ============================================================================

async function initPlugin(pluginName) {
  console.log(chalk.blue(`🚀 Creating plugin: ${pluginName}`));
  
  // Ask for plugin details
  const answers = await inquirer.prompt([
    {
      type: 'input',
      name: 'description',
      message: 'Plugin description:',
      default: `${pluginName} plugin for JARVIS`
    },
    {
      type: 'input',
      name: 'author',
      message: 'Author name:',
      default: 'JARVIS Developer'
    },
    {
      type: 'list',
      name: 'runtime',
      message: 'Runtime:',
      choices: ['python', 'node', 'go'],
      default: 'python'
    },
    {
      type: 'checkbox',
      name: 'scopes',
      message: 'Required permissions:',
      choices: [
        'files.read',
        'files.write',
        'calendar.read',
        'calendar.write',
        'email.read',
        'email.send',
        'system.info',
        'network.access'
      ]
    }
  ]);

  const pluginDir = path.join(process.cwd(), 'plugins', 'community', pluginName);
  
  // Create plugin directory structure
  fs.mkdirSync(path.join(pluginDir, 'src'), { recursive: true });
  fs.mkdirSync(path.join(pluginDir, 'tests'), { recursive: true });

  // Create manifest.json
  const manifest = {
    name: pluginName,
    version: '0.1.0',
    description: answers.description,
    author: answers.author,
    capabilities: [
      {
        name: 'example_capability',
        description: 'Example capability',
        input_schema: {
          type: 'object',
          properties: {
            input: { type: 'string' }
          },
          required: ['input']
        },
        output_schema: {
          type: 'object',
          properties: {
            result: { type: 'string' }
          }
        },
        requires_confirmation: false,
        scopes: answers.scopes
      }
    ],
    permissions: {
      scopes: answers.scopes,
      sensitive_data: [],
      network_access: answers.scopes.includes('network.access')
    },
    lifecycle: {
      startup: answers.runtime === 'python' ? 'python main.py' : 'npm start',
      health_check: '/health',
      shutdown: 'SIGTERM'
    },
    runtime: answers.runtime,
    runtime_version: answers.runtime === 'python' ? '>=3.11' : '>=18.0.0'
  };

  fs.writeFileSync(
    path.join(pluginDir, 'manifest.json'),
    JSON.stringify(manifest, null, 2)
  );

  // Create source files based on runtime
  if (answers.runtime === 'python') {
    createPythonPlugin(pluginDir, pluginName);
  } else if (answers.runtime === 'node') {
    createNodePlugin(pluginDir, pluginName);
  }

  // Create README
  const readme = `# ${pluginName}

${answers.description}

## Installation

\`\`\`bash
npm install
# or
pip install -r requirements.txt
\`\`\`

## Development

\`\`\`bash
npm run dev
# or
python main.py
\`\`\`

## Testing

\`\`\`bash
npm test
# or
pytest
\`\`\`

## Capabilities

- \`example_capability\`: Example capability

## Required Permissions

${answers.scopes.map(s => `- ${s}`).join('\n')}

## Author

${answers.author}
`;

  fs.writeFileSync(path.join(pluginDir, 'README.md'), readme);

  console.log(chalk.green(`✅ Plugin created at: ${pluginDir}`));
  console.log(chalk.yellow('\nNext steps:'));
  console.log(chalk.white(`  cd ${pluginDir}`));
  console.log(chalk.white(`  ${answers.runtime === 'python' ? 'pip install -r requirements.txt' : 'npm install'}`));
  console.log(chalk.white(`  ${answers.runtime === 'python' ? 'python main.py' : 'npm run dev'}`));
}

function createPythonPlugin(pluginDir, pluginName) {
  // main.py
  const mainPy = `"""
${pluginName} Plugin for JARVIS
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Any, Dict

app = FastAPI()


class CapabilityInput(BaseModel):
    """Input for example_capability"""
    input: str


class CapabilityOutput(BaseModel):
    """Output for example_capability"""
    result: str


@app.post("/execute/example_capability")
async def example_capability(data: CapabilityInput) -> CapabilityOutput:
    """
    Example capability implementation
    """
    # Your plugin logic here
    result = f"Processed: {data.input}"
    return CapabilityOutput(result=result)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "plugin": "${pluginName}"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
`;

  fs.writeFileSync(path.join(pluginDir, 'main.py'), mainPy);

  // requirements.txt
  const requirements = `fastapi>=0.104.0
uvicorn>=0.24.0
pydantic>=2.5.0
`;

  fs.writeFileSync(path.join(pluginDir, 'requirements.txt'), requirements);

  // test file
  const testPy = `"""
Tests for ${pluginName} plugin
"""

import pytest
from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_example_capability():
    response = client.post(
        "/execute/example_capability",
        json={"input": "test"}
    )
    assert response.status_code == 200
    assert "result" in response.json()


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
`;

  fs.writeFileSync(path.join(pluginDir, 'tests', 'test_plugin.py'), testPy);
}

function createNodePlugin(pluginDir, pluginName) {
  // index.js
  const indexJs = `/**
 * ${pluginName} Plugin for JARVIS
 */

const express = require('express');
const app = express();

app.use(express.json());

app.post('/execute/example_capability', (req, res) => {
  const { input } = req.body;
  
  // Your plugin logic here
  const result = \`Processed: \${input}\`;
  
  res.json({ result });
});

app.get('/health', (req, res) => {
  res.json({ status: 'healthy', plugin: '${pluginName}' });
});

const PORT = process.env.PORT || 8080;
app.listen(PORT, () => {
  console.log(\`${pluginName} plugin running on port \${PORT}\`);
});
`;

  fs.writeFileSync(path.join(pluginDir, 'src', 'index.js'), indexJs);

  // package.json
  const packageJson = {
    name: pluginName,
    version: '0.1.0',
    main: 'src/index.js',
    scripts: {
      dev: 'nodemon src/index.js',
      start: 'node src/index.js',
      test: 'jest'
    },
    dependencies: {
      express: '^4.18.2'
    },
    devDependencies: {
      nodemon: '^3.0.1',
      jest: '^29.7.0',
      supertest: '^6.3.3'
    }
  };

  fs.writeFileSync(
    path.join(pluginDir, 'package.json'),
    JSON.stringify(packageJson, null, 2)
  );
}

// ============================================================================
// Plugin Validation
// ============================================================================

function validatePlugin(manifestPath) {
  console.log(chalk.blue(`🔍 Validating plugin manifest: ${manifestPath}`));
  
  try {
    const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
    
    // Required fields
    const required = ['name', 'version', 'description', 'author', 'capabilities', 'permissions', 'lifecycle'];
    const missing = required.filter(field => !manifest[field]);
    
    if (missing.length > 0) {
      console.log(chalk.red(`❌ Missing required fields: ${missing.join(', ')}`));
      return false;
    }
    
    // Version format
    if (!/^\d+\.\d+\.\d+$/.test(manifest.version)) {
      console.log(chalk.red(`❌ Invalid version format: ${manifest.version}`));
      return false;
    }
    
    // Capabilities
    if (!Array.isArray(manifest.capabilities) || manifest.capabilities.length === 0) {
      console.log(chalk.red('❌ Plugin must have at least one capability'));
      return false;
    }
    
    // Security warnings
    const warnings = [];
    if (manifest.permissions.scopes.includes('files.delete')) {
      warnings.push('Plugin has file deletion permissions');
    }
    if (manifest.permissions.scopes.includes('system.control')) {
      warnings.push('Plugin has system control permissions');
    }
    if (manifest.permissions.network_access && !manifest.permissions.network) {
      warnings.push('Network access enabled without restrictions');
    }
    
    console.log(chalk.green('✅ Manifest is valid'));
    
    if (warnings.length > 0) {
      console.log(chalk.yellow('\n⚠️  Security warnings:'));
      warnings.forEach(w => console.log(chalk.yellow(`  - ${w}`)));
    }
    
    return true;
  } catch (error) {
    console.log(chalk.red(`❌ Error validating manifest: ${error.message}`));
    return false;
  }
}

// ============================================================================
// Development Server
// ============================================================================

function devServer() {
  console.log(chalk.blue('🚀 Starting JARVIS development environment...'));
  
  try {
    execSync('docker-compose up', { stdio: 'inherit' });
  } catch (error) {
    console.log(chalk.red('❌ Failed to start development server'));
    process.exit(1);
  }
}

// ============================================================================
// CLI Configuration
// ============================================================================

program
  .name('jarvis-cli')
  .description('JARVIS AI OS development tools')
  .version('0.1.0');

program
  .command('init <plugin-name>')
  .description('Create a new plugin')
  .action(initPlugin);

program
  .command('plugin:validate <manifest-path>')
  .description('Validate a plugin manifest')
  .action(validatePlugin);

program
  .command('dev')
  .description('Start development environment')
  .action(devServer);

program
  .command('test')
  .description('Run tests')
  .action(() => {
    execSync('npm test', { stdio: 'inherit' });
  });

program
  .command('build')
  .description('Build for production')
  .action(() => {
    execSync('npm run build', { stdio: 'inherit' });
  });

program.parse();
