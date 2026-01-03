"""Resume parser to extract text and structure from DOCX/PDF files."""
import re
from pathlib import Path
from typing import Dict, List, Optional
from docx import Document
import PyPDF2


class ResumeParser:
    """Parse resume files and extract structured content."""
    
    def __init__(self):
        self.sections = {
            'experience': ['experience', 'work experience', 'employment', 'professional experience'],
            'skills': ['skills', 'technical skills', 'core competencies', 'expertise'],
            'achievements': ['achievements', 'accomplishments', 'key achievements'],
            'education': ['education', 'academic', 'qualifications'],
            'summary': ['summary', 'profile', 'about', 'overview'],
        }
    
    def parse_docx(self, file_path: str) -> Dict[str, any]:
        """Parse a DOCX file and extract structured content."""
        doc = Document(file_path)
        
        # Extract all text with better handling
        full_text = []
        raw_paragraphs = []
        
        # Extract from paragraphs
        for paragraph in doc.paragraphs:
            text = paragraph.text.strip()
            if text:
                full_text.append(text)
                raw_paragraphs.append(text)
        
        # Extract from tables if present (more thorough - handle nested structures)
        for table in doc.tables:
            table_text_parts = []
            for row in table.rows:
                row_cells = []
                for cell in row.cells:
                    # Get all text from cell - paragraphs, runs, nested tables
                    cell_text_parts = []
                    
                    # Get text from paragraphs
                    for para in cell.paragraphs:
                        para_text = para.text.strip()
                        if para_text:
                            cell_text_parts.append(para_text)
                    
                    # Get text from runs (in case paragraph.text doesn't capture everything)
                    for para in cell.paragraphs:
                        run_text = ''.join([run.text for run in para.runs if run.text.strip()])
                        if run_text.strip() and run_text.strip() not in cell_text_parts:
                            cell_text_parts.append(run_text.strip())
                    
                    # Handle nested tables
                    for nested_table in cell.tables:
                        for nested_row in nested_table.rows:
                            nested_cells = [c.text.strip() for c in nested_row.cells if c.text.strip()]
                            if nested_cells:
                                cell_text_parts.append(' | '.join(nested_cells))
                    
                    # Combine all cell text
                    cell_text = ' '.join(cell_text_parts).strip()
                    if cell_text:
                        row_cells.append(cell_text)
                        # Also add individual parts if substantial
                        for part in cell_text_parts:
                            if len(part) > 15:
                                table_text_parts.append(part)
                
                # Add row as combined text
                if row_cells:
                    row_text = ' | '.join(row_cells)
                    table_text_parts.append(row_text)
            
            # Add all table text to full_text
            for text in table_text_parts:
                if text and text not in full_text:
                    full_text.append(text)
                    raw_paragraphs.append(text)
        
        # Also try to extract from runs (for formatted text)
        for paragraph in doc.paragraphs:
            if not paragraph.text.strip():
                # Check if there's text in runs
                run_text = ''.join([run.text for run in paragraph.runs if run.text.strip()])
                if run_text.strip():
                    full_text.append(run_text.strip())
                    raw_paragraphs.append(run_text.strip())
        
        text = '\n'.join(full_text)
        
        # If we got very little text, try a more aggressive extraction
        if len(text) < 2000:
            # Try extracting all text more aggressively
            all_text_parts = []
            for para in doc.paragraphs:
                para_text = para.text.strip()
                if para_text:
                    all_text_parts.append(para_text)
            
            # Also get text from all runs
            for para in doc.paragraphs:
                run_text = ''.join([run.text for run in para.runs])
                if run_text.strip() and run_text.strip() not in all_text_parts:
                    all_text_parts.append(run_text.strip())
            
            text = '\n'.join(all_text_parts)
            full_text = all_text_parts
            raw_paragraphs = all_text_parts
        
        # Parse structured sections
        structured = self._parse_sections(text)
        structured['full_text'] = text
        structured['raw_paragraphs'] = raw_paragraphs
        
        return structured
    
    def parse_pdf(self, file_path: str) -> Dict[str, any]:
        """Parse a PDF file and extract structured content."""
        text_parts = []
        
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text_parts.append(page.extract_text())
        
        text = '\n'.join(text_parts)
        
        structured = self._parse_sections(text)
        structured['full_text'] = text
        structured['raw_paragraphs'] = [p for p in text.split('\n') if p.strip()]
        
        return structured
    
    def _parse_sections(self, text: str) -> Dict[str, any]:
        """Parse text into structured sections."""
        structured = {
            'experience': [],
            'skills': [],
            'achievements': [],
            'education': [],
            'summary': '',
            'other': []
        }
        
        lines = text.split('\n')
        current_section = None
        current_content = []
        
        for line in lines:
            line_lower = line.lower().strip()
            
            # Check if this line is a section header
            section_found = None
            for section_name, keywords in self.sections.items():
                if any(keyword in line_lower for keyword in keywords):
                    # Save previous section
                    if current_section and current_content:
                        content = '\n'.join(current_content).strip()
                        if current_section in structured:
                            if isinstance(structured[current_section], list):
                                structured[current_section].append(content)
                            else:
                                structured[current_section] = content
                    
                    # Start new section
                    current_section = section_name
                    current_content = []
                    section_found = True
                    break
            
            if not section_found and current_section:
                # Continue current section
                if line.strip():
                    current_content.append(line.strip())
            elif not section_found and not current_section:
                # Unclassified content
                if line.strip() and len(line.strip()) > 10:
                    structured['other'].append(line.strip())
        
        # Save last section
        if current_section and current_content:
            content = '\n'.join(current_content).strip()
            if current_section in structured:
                if isinstance(structured[current_section], list):
                    structured[current_section].append(content)
                else:
                    structured[current_section] = content
        
        return structured
    
    def parse(self, file_path: str) -> Dict[str, any]:
        """Parse a resume file (DOCX or PDF)."""
        path = Path(file_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Resume file not found: {file_path}")
        
        if path.suffix.lower() == '.docx':
            return self.parse_docx(str(path))
        elif path.suffix.lower() == '.pdf':
            return self.parse_pdf(str(path))
        else:
            raise ValueError(f"Unsupported file format: {path.suffix}. Supported: .docx, .pdf")
    
    def to_markdown(self, parsed_data: Dict[str, any]) -> str:
        """Convert parsed data to markdown format."""
        md_parts = []
        
        if parsed_data.get('summary'):
            md_parts.append(f"## Summary\n\n{parsed_data['summary']}\n")
        
        if parsed_data.get('experience'):
            md_parts.append("## Experience\n")
            for exp in parsed_data['experience']:
                md_parts.append(f"{exp}\n")
        
        if parsed_data.get('skills'):
            md_parts.append("## Skills\n")
            for skill in parsed_data['skills']:
                md_parts.append(f"{skill}\n")
        
        if parsed_data.get('achievements'):
            md_parts.append("## Achievements\n")
            for achievement in parsed_data['achievements']:
                md_parts.append(f"{achievement}\n")
        
        if parsed_data.get('education'):
            md_parts.append("## Education\n")
            for edu in parsed_data['education']:
                md_parts.append(f"{edu}\n")
        
        return '\n'.join(md_parts)

