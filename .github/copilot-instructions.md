# AgriSathi Copilot Instructions

<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## Project Context
This is AgriSathi - a farming companion application that combines AI-powered tools with indigenous wisdom for inclusive agriculture in Nepal.

## Key Guidelines

### Code Style
- Follow PEP 8 conventions for Python code
- Use descriptive variable names in English with comments in Nepali where culturally relevant
- Maintain consistent error handling with user-friendly messages in Nepali

### Multilingual Support
- Always provide text content in multiple languages (Nepali, Gurung, Magar)
- Use Unicode properly for Devanagari script
- Consider cultural context when generating messages or advice

### Agricultural Domain
- Focus on crops relevant to Nepal: rice, wheat, maize, millet, barley
- Consider monsoon patterns and elevation differences
- Respect traditional farming practices and indigenous knowledge

### Technology Considerations
- Prioritize offline functionality and SMS compatibility
- Ensure image processing works with low-quality photos
- Design for low-bandwidth environments

### API Design
- Include language parameter in all user-facing endpoints
- Provide demo/fallback data when external services are unavailable
- Return culturally appropriate error messages

### Database Design
- Store multilingual content efficiently
- Track farmer demographics and cultural backgrounds
- Log interactions for analytics and improvement

### AI/ML Features
- Focus on crop diseases common in Nepal
- Provide confidence scores with predictions
- Include actionable treatment recommendations
- Consider seasonal and regional variations

### Communication Features
- Support both SMS and voice for accessibility
- Format messages for 160-character SMS limits
- Use appropriate honorifics and cultural greetings

## File Structure
- `/src/` - Core application modules
- `/dashboard/` - Streamlit dashboard for analytics
- `/tests/` - Test files
- `/models/` - AI model files
- `/config/` - Configuration files

## Important Notes
- This application serves diverse farming communities with varying technology access
- Cultural sensitivity is paramount in all user interactions
- Traditional knowledge should be respected and integrated, not replaced
- Focus on practical, actionable advice for farmers
