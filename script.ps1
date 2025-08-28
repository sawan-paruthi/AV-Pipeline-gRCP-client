Start-Transcript -Path "output.log"

# Variables
$PythonMinVersion = "3.8.0"
$PythonVersion = "3.9.7"
$VenvDir = "grpc_client_venv"
$RequirementsFile = "requirements.txt"
$ClientScript = "main.py"
$PythonInstallDir = "$env:TEMP\python_install"


# Function to check Python version
function Check-PythonVersion {
    $pythonCommands = @("python", "python3")
    foreach ($cmd in $pythonCommands) {
        $python = Get-Command $cmd -ErrorAction SilentlyContinue
        if ($python) {
            $version = & $python --version
            $version = $version -replace "Python ", ""
            try {
                $versionObj = [System.Version]::Parse($version)
                $minVersionObj = [System.Version]::Parse($PythonMinVersion)
                if ($versionObj -ge $minVersionObj) {
                    Write-Host "Found Python $version"
                    return $python.Source
                } else {
                    Write-Host "Python $version found, but version >= $PythonMinVersion is required"
                }
            } catch {
                Write-Host "Unable to parse Python version: $version"
            }
        }
    }
    Write-Host "No suitable Python 3 (version >= $PythonMinVersion) found"
    return $null
}

# Function to install Python
function Install-Python {
    Write-Host "Installing Python $PythonVersion..."
    $url = "https://www.python.org/ftp/python/$PythonVersion/python-$PythonVersion-amd64.exe"
    $installer = "$PythonInstallDir\python-installer.exe"
    New-Item -ItemType Directory -Force -Path $PythonInstallDir | Out-Null
    Invoke-WebRequest -Uri $url -OutFile $installer
    Start-Process -FilePath $installer -ArgumentList "/quiet InstallAllUsers=0 PrependPath=1" -Wait
    $pythonExec = "$env:LOCALAPPDATA\Programs\Python\Python39\python.exe"
    if (Test-Path $pythonExec) {
        Write-Host "Python $PythonVersion installed successfully"
        return $pythonExec
    } else {
        Write-Error "Failed to install Python"
        exit 1
    }
}

# Function to create and activate virtual environment
function Setup-Venv {
    param ($PythonExec)
    Write-Host "Creating virtual environment..."
    & $PythonExec -m venv $VenvDir
    . "$VenvDir\Scripts\Activate.ps1"
}

# Function to install dependencies
function Install-Requirements {
    Write-Host "Installing dependencies from $RequirementsFile..."
    pip install --upgrade pip
    pip install -r $RequirementsFile
}

# Function to run the gRPC client
function Run-Client {
    Write-Host "Running gRPC client"
    python $ClientScript 
    if ($LASTEXITCODE -ne 0) {
        Write-Host "Error occurred while running the gRPC client script." -ForegroundColor Red
    } else {
        Write-Host "gRPC client ran successfully." -ForegroundColor Green
    }
}

# Function to clean up
function Cleanup {
    Write-Host "Cleaning up..."
    if (Test-Path $VenvDir) {
        deactivate -ErrorAction SilentlyContinue
        Remove-Item -Recurse -Force $VenvDir
    }
    if ($script:PythonInstalled) {
        Write-Host "Removing installed Python..."
        Start-Process -FilePath "$env:LOCALAPPDATA\Programs\Python\Python39\unins000.exe" -ArgumentList "/SILENT" -Wait -ErrorAction SilentlyContinue
    }
}

# Main execution
Write-Host "Starting setup and run process..."

# Check for Python
$PythonExec = Check-PythonVersion
if (-Not $PythonExec) {
    $PythonExec = Install-Python
    $script:PythonInstalled = $true
}

# Set up virtual environment
Setup-Venv -PythonExec $PythonExec

# Install requirements
Install-Requirements

# Run the client
Run-Client

# Clean up
Cleanup

Write-Host "Process completed successfully!"

Stop-Transcript