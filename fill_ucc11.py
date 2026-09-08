import pypdf

def fill_ucc11_form():
    # Load the blank form
    input_pdf = 'ucc-11.pdf'
    output_pdf = 'ucc-11-filled.pdf'
    
    reader = pypdf.PdfReader(input_pdf)
    writer = pypdf.PdfWriter()
    writer.append(reader)

    # ---------------------------------------------------------
    # ENTER YOUR INFORMATION HERE
    # ---------------------------------------------------------
    submitter_name_phone = "Larry Menzie / | 703-459-0742"
    submitter_email = "lm22193@gmail.com"
    return_address = "Larry Menzie\839 Little Bay Ave\Norfolk, VA 23503"
    # ---------------------------------------------------------

    # Map the data to the PDF's internal field names
    form_data = {
        # Contact Information
        'A SUBMITTER NAME  PHONE optional': submitter_name_phone,
        'B EMAIL CONTACT AT SUBMITTER': submitter_email,
        'Text1': return_address,  # This maps to 'C. RETURN SEARCH RESULTS TO'
        
        # Target Company Name (Must be exact)
        '1a ORGANIZATIONS NAME': 'DHR Logistics, Inc.',
        
        # Checkboxes (State values required by this specific PDF's formatting)
        'Group7': '/Choice2',  # Selects "CERTIFIED"
        'Group8': '/Choice2',  # Selects "ALL" (Unlapsed & Lapsed records)
        'Group9': '/Choice1',  # Selects "YES" (Include copies)
        'Group10': '/Choice1'  # Selects "YES" (Include all available liens in index)
    }

    # Apply the data to Page 2 (which is index 1, where the actual form fields are)
    writer.update_page_form_field_values(writer.pages[1], form_data)

    # Save the filled PDF
    with open(output_pdf, 'wb') as output_file:
        writer.write(output_file)
        
    print(f"Successfully generated {output_pdf}")

if __name__ == "__main__":
    fill_ucc11_form()