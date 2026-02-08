#!/bin/bash

# SGPA Implementation Verification Script

echo "======================================"
echo "SGPA Implementation Verification"
echo "======================================"
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo "1. Checking Python version..."
python3 --version
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Python 3 is installed${NC}"
else
    echo -e "${RED}✗ Python 3 is not installed${NC}"
    exit 1
fi
echo ""

# Check if virtual environment exists
echo "2. Checking virtual environment..."
if [ -d "venv" ]; then
    echo -e "${GREEN}✓ Virtual environment exists${NC}"
else
    echo -e "${YELLOW}! Virtual environment not found${NC}"
    echo "  Creating virtual environment..."
    python3 -m venv venv
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓ Virtual environment created${NC}"
    else
        echo -e "${RED}✗ Failed to create virtual environment${NC}"
        exit 1
    fi
fi
echo ""

# Activate virtual environment
echo "3. Activating virtual environment..."
source venv/bin/activate
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Virtual environment activated${NC}"
else
    echo -e "${RED}✗ Failed to activate virtual environment${NC}"
    exit 1
fi
echo ""

# Check if requirements.txt exists
echo "4. Checking requirements.txt..."
if [ -f "requirements.txt" ]; then
    echo -e "${GREEN}✓ requirements.txt exists${NC}"
else
    echo -e "${RED}✗ requirements.txt not found${NC}"
    exit 1
fi
echo ""

# Install dependencies
echo "5. Installing dependencies..."
pip install -r requirements.txt > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ Dependencies installed successfully${NC}"
else
    echo -e "${RED}✗ Failed to install dependencies${NC}"
    echo "  Run manually: pip install -r requirements.txt"
fi
echo ""

# Check if .env file exists
echo "6. Checking .env file..."
if [ -f ".env" ]; then
    echo -e "${GREEN}✓ .env file exists${NC}"
else
    echo -e "${YELLOW}! .env file not found${NC}"
    echo "  Please create a .env file with your API keys"
fi
echo ""

# Verify file structure
echo "7. Verifying file structure..."

files_to_check=(
    ".streamlit/config.toml"
    "main.py"
    "components/sidebar.py"
    "components/tab_explain.py"
    "components/tab_summary.py"
    "components/tab_quiz.py"
    "components/tab_flashcards.py"
    "components/tab_keypoints.py"
    "components/tab_progress.py"
    "core/explainer.py"
    "core/summarizer.py"
    "core/quizzer.py"
    "core/flashcards.py"
    "core/keypoints.py"
    "utils/logger.py"
    "utils/quiz_storage.py"
)

all_files_exist=true
for file in "${files_to_check[@]}"; do
    if [ -f "$file" ]; then
        echo -e "  ${GREEN}✓${NC} $file"
    else
        echo -e "  ${RED}✗${NC} $file"
        all_files_exist=false
    fi
done

if [ "$all_files_exist" = true ]; then
    echo -e "${GREEN}✓ All required files exist${NC}"
else
    echo -e "${RED}✗ Some required files are missing${NC}"
fi
echo ""

# Check Python syntax
echo "8. Checking Python syntax..."
python3 -m py_compile main.py 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ main.py syntax OK${NC}"
else
    echo -e "${RED}✗ main.py has syntax errors${NC}"
fi

python3 -m py_compile components/*.py 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ components/*.py syntax OK${NC}"
else
    echo -e "${RED}✗ Some component files have syntax errors${NC}"
fi

python3 -m py_compile core/*.py 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ core/*.py syntax OK${NC}"
else
    echo -e "${RED}✗ Some core files have syntax errors${NC}"
fi

python3 -m py_compile utils/*.py 2>&1
if [ $? -eq 0 ]; then
    echo -e "${GREEN}✓ utils/*.py syntax OK${NC}"
else
    echo -e "${RED}✗ Some utility files have syntax errors${NC}"
fi
echo ""

# Check logs directory
echo "9. Checking logs directory..."
if [ -d "logs" ]; then
    echo -e "${GREEN}✓ logs directory exists${NC}"
else
    echo -e "${YELLOW}! logs directory not found${NC}"
    echo "  Creating logs directory..."
    mkdir -p logs
    echo -e "${GREEN}✓ logs directory created${NC}"
fi
echo ""

# Summary
echo "======================================"
echo "Verification Complete"
echo "======================================"
echo ""
echo "Next steps:"
echo "1. Ensure your .env file contains valid API keys"
echo "2. Run the application: streamlit run main.py"
echo "3. Test each tab according to IMPLEMENTATION_SUMMARY.md"
echo ""
echo -e "${GREEN}Ready to test!${NC}"
