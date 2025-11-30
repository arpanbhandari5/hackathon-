from datetime import datetime, timedelta
from typing import Dict, Any, List
import calendar

class IndigenousCalendarService:
    """Service for indigenous calendar-based farming advice"""
    
    def __init__(self):
        # Translation dictionaries
        self.translations = {
            'english': {
                'months': {
                    'पौष': 'Poush (Dec-Jan)', 'माघ': 'Magh (Jan-Feb)', 
                    'फागुन': 'Falgun (Feb-Mar)', 'चैत': 'Chaitra (Mar-Apr)',
                    'बैशाख': 'Baisakh (Apr-May)', 'जेठ': 'Jestha (May-Jun)',
                    'आषाढ': 'Ashadh (Jun-Jul)', 'साउन': 'Shrawan (Jul-Aug)',
                    'भदौ': 'Bhadra (Aug-Sep)', 'आश्विन': 'Ashwin (Sep-Oct)',
                    'कार्तिक': 'Kartik (Oct-Nov)', 'मंसिर': 'Mangsir (Nov-Dec)'
                },
                'crops': {
                    'rice': 'Rice', 'wheat': 'Wheat', 'maize': 'Maize', 
                    'millet': 'Millet', 'barley': 'Barley', 'buckwheat': 'Buckwheat',
                    'sugarcane': 'Sugarcane', 'mustard': 'Mustard'
                },
                'advice': {
                    'धान रोप्ने उत्तम समय': 'Best time for rice transplanting',
                    'गहुँ छर्ने समय': 'Time for wheat sowing',
                    'मकै रोप्ने समय': 'Time for maize planting',
                    'कोदो रोप्ने समय': 'Time for millet planting',
                    'धान बिजारोपण': 'Rice seedling transplantation',
                    'गहुँ छर्ने': 'Wheat sowing',
                    'जौ छर्ने': 'Barley sowing',
                    'फापर छर्ने': 'Buckwheat sowing',
                    'धान रोप्ने मुख्य समय': 'Main rice planting season',
                    'उखु रोप्ने': 'Sugarcane planting',
                    'तोरी छर्ने': 'Mustard sowing'
                },
                'wisdom': {
                    'मनसुन अघि खेत तयार गर्नुहोस्': 'Prepare fields before monsoon',
                    'माटो गन्ध सुँग्दा रोप्ने समय थाहा हुन्छ': 'Smelling soil tells the right planting time',
                    'हावाको दिशा हेरेर काम गर्नुहोस्': 'Work according to wind direction'
                }
            }
        }
        
        # Indigenous calendar systems for different cultures in Nepal
        self.calendars = {
            'nepali': {
                'months': [
                    'चैत', 'बैशाख', 'जेठ', 'असार', 'साउन', 'भदौ',
                    'आश्विन', 'कार्तिक', 'मंसिर', 'पुष', 'माघ', 'फाल्गुण'
                ],
                'seasons': {
                    'बसन्त': ['चैत', 'बैशाख', 'जेठ'],
                    'गर्मी': ['असार', 'साउन', 'भदौ'],
                    'शरद': ['आश्विन', 'कार्तिक', 'मंसिर'],
                    'जाडो': ['पुष', 'माघ', 'फाल्गुण']
                }
            }
        }
        
        # Comprehensive crop calendar for Nepal (Enhanced with AI-supported crops)
        self.crop_calendar = {
            'बैशाख': {  # Apr-May
                'धान': {
                    'activity': 'बिरुवा तयारी/धानको नर्सरी (पहाडी)',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'बिउ छान्नुहोस्, नर्सरी ओछ्यान तयार गर्नुहोस्',
                    'disease_watch': 'बिउ सड्न र कीराको ध्यान दिनुहोस्'
                },
                'गहुँ': {
                    'activity': 'गहुँ भण्डारण/खेत तयारी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'कटाई सकिएपछि सुकाउनुहोस्',
                    'disease_watch': 'भण्डारणमा कीराको ध्यान दिनुहोस्'
                },
                'मकै': {
                    'activity': 'मकै रोपाइँ (पहाडी)',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'राम्रो बिउ छान्नुहोस्, उचित दूरी राख्नुहोस्',
                    'disease_watch': 'AI: Common Rust, Blight को लक्षण हेर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु कटाई/भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'पाकेको आलु छिट्टै निकाल्नुहोस्',
                    'disease_watch': 'AI: Early Blight, Late Blight को जाँच गर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा रोपाइँ',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'स्वस्थ विरुवा रोप्नुहोस्',
                    'disease_watch': 'AI: Bacterial Spot, Leaf Mold हेर्नुहोस्'
                },
                'तरकारी': 'फलफूल र रोपाइँ',
                'तोरी/तेलहन': 'तोरी कटाई'
            },
            'जेठ': {  # May-Jun
                'धान': {
                    'activity': 'रोपाइँ तयारी/सिञ्चाई',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'खेत जोत्नुहोस्, पानी व्यवस्था गर्नुहोस्',
                    'disease_watch': 'नर्सरीमा रोग लक्षण हेर्नुहोस्'
                },
                'गहुँ': {
                    'activity': 'बिउ संरक्षण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'सुकाएर राम्रो ठाउँमा भण्डारण गर्नुहोस्',
                    'disease_watch': 'भण्डारणमा ढुसी, कीराको ध्यान दिनुहोस्'
                },
                'मकै': {
                    'activity': 'मकै हुर्कने',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'माटो नरम राख्नुहोस्, सिँचाई गर्नुहोस्',
                    'disease_watch': 'AI: Corn Rust, Leaf Blight को जाँच गर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'ओसिलो र अँध्यारो ठाउँमा भण्डारण गर्नुहोस्',
                    'disease_watch': 'AI: भण्डारण रोग हेर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा हुर्कने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'नियमित सिँचाई, सहारा दिनुहोस्',
                    'disease_watch': 'AI: Mosaic Virus, Bacterial Wilt हेर्नुहोस्'
                },
                'तरकारी': 'लौका, तर, भिन्डी',
                'तोरी/तेलहन': '-'
            },
            'असार': {  # Jun-Jul (Monsoon Start)
                'धान': {
                    'activity': '🌧️धान रोपाइँ (मुख्य समय)',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'मनसुनको सुरुमा रोप्नुहोस्',
                    'disease_watch': 'AI: Brown Spot, Leaf Scald को उच्च जोखिम'
                },
                'गहुँ': {
                    'activity': 'बिउ संरक्षण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'ओसिलो हुनबाट बचाउनुहोस्',
                    'disease_watch': 'ढुसी र कीराको ध्यान दिनुहोस्'
                },
                'मकै': {
                    'activity': 'मकै हुर्कने/फूल फुल्ने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'मनसुनमा जल निकासको व्यवस्था गर्नुहोस्',
                    'disease_watch': 'AI: Gray Leaf Spot, Rust रोग बढ्छ'
                },
                'आलु': {
                    'activity': 'आलु नर्सरी तयारी',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'बिउ आलु छान्नुहोस्',
                    'disease_watch': 'AI: स्वस्थ बिउ आलु प्रयोग गर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल लाग्ने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'मनसुनमा पानी जम्न नदिनुहोस्',
                    'disease_watch': 'AI: Late Blight, Septoria Leaf Spot हेर्नुहोस्'
                },
                'तरकारी': 'हरियो साग, बन्दा',
                'तोरी/तेलहन': '-'
            },
            'साउन': {  # Jul-Aug (Peak Monsoon)
                'धान': {
                    'activity': 'खेत सिँचाई, खरपाती नियन्त्रण',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'पानीको स्तर नियन्त्रण गर्नुहोस्',
                    'disease_watch': 'AI: Bacterial Blight, Sheath Blight बढ्छ'
                },
                'गहुँ': {
                    'activity': 'बिउ संरक्षण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'ओसिलो र कीराबाट बचाउनुहोस्',
                    'disease_watch': 'भण्डारणमा ढुसी लाग्न सक्छ'
                },
                'मकै': {
                    'activity': 'मकै काँडामार्ने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'पानी जम्न नदिनुहोस्, हावा चल्ने व्यवस्था गर्नुहोस्',
                    'disease_watch': 'AI: Northern Leaf Blight, मनसुनी रोग बढ्छ'
                },
                'आलु': {
                    'activity': 'आलु रोपाइँ तयारी',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'उचित खेत तयारी गर्नुहोस्',
                    'disease_watch': 'AI: मनसुनी रोगको तयारी गर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल तुड्ने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'बिरुवालाई सहारा दिनुहोस्',
                    'disease_watch': 'AI: Target Spot, Leaf Curl मनसुनमा बढ्छ'
                },
                'तरकारी': 'बन्दा, गोलभेंडा',
                'तोरी/तेलहन': '-'
            },
            'भदौ': {  # Aug-Sep (Late Monsoon)
                'धान': {
                    'activity': 'धान हुर्कने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'रोग नियन्त्रणमा ध्यान दिनुहोस्',
                    'disease_watch': 'AI: Blast, Brown Spot को उच्च जोखिम'
                },
                'गहुँ': {
                    'activity': 'खेत तयारी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'हलो जोत्न सुरु गर्नुहोस्',
                    'disease_watch': 'खेतमा अघिल्लो बालीको अवशेष सफा गर्नुहोस्'
                },
                'मकै': {
                    'activity': '🌽मकै पाक्ने',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'पाकेको मकै छिट्टै निकाल्नुहोस्',
                    'disease_watch': 'AI: Ear Rot, Stalk Rot को जाँच गर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु रोपाइँ',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'उचित दूरी राख्नुहोस्',
                    'disease_watch': 'AI: स्वस्थ बिउ आलु प्रयोग गर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा हुर्कने',
                    'ai_disease_risk': 'उच्च',
                    'care_tips': 'पानी जम्न नदिनुहोस्',
                    'disease_watch': 'AI: Bacterial Spot, Mosaic Virus हेर्नुहोस्'
                },
                'तरकारी': 'बोडी, सिमी',
                'तोरी/तेलहन': 'तोरी तयारी'
            },
            'आश्विन': {  # Sep-Oct (Post-Monsoon)
                'धान': {
                    'activity': 'धान पाक्ने, कटाई सुरु',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'पाकेको धान छिट्टै काट्नुहोस्',
                    'disease_watch': 'AI: False Smut, Grain Discoloration हेर्नुहोस्'
                },
                'गहुँ': {
                    'activity': 'गहुँ रोप्ने तयारी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'खेत तयारी पूरा गर्नुहोस्',
                    'disease_watch': 'राम्रो बिउ छान्नुहोस्'
                },
                'मकै': {
                    'activity': 'मकै कटाई/भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'राम्रोसँग सुकाउनुहोस्',
                    'disease_watch': 'AI: Storage Pests, Aspergillus हेर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु हुर्कने',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'माटो नरम राख्नुहोस्',
                    'disease_watch': 'AI: Early Blight को लक्षण देख्न सक्छ'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल तुड्ने',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'नियमित फल तुड्नुहोस्',
                    'disease_watch': 'AI: Fruit Rot, Anthracnose हेर्नुहोस्'
                },
                'तरकारी': 'आलु रोपाइँ',
                'तोरी/तेलहन': 'तोरी बिउ छर्ने'
            },
            'कार्तिक': {  # Oct-Nov (Post-Monsoon/Winter Start)
                'धान': {
                    'activity': '🌾धान कटाई',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'राम्रो मौसममा काट्नुहोस्',
                    'disease_watch': 'AI: कटाई पछि भण्डारण रोग हेर्नुहोस्'
                },
                'गहुँ': {
                    'activity': '🌾गहुँ रोपाइँ',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'उचित समयमा रोप्नुहोस्',
                    'disease_watch': 'बिउ र माटो स्वस्थ होस्'
                },
                'मकै': {
                    'activity': 'मकै भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'राम्रोसँग सुकाएर भण्डारण गर्नुहोस्',
                    'disease_watch': 'AI: Storage Insects, Fungal Diseases हेर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु हुर्कने',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'माटो भुरभुरे राख्नुहोस्',
                    'disease_watch': 'AI: Late Blight को संभावना कम'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल तुड्ने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'ठंडीमा बिरुवा बचाउनुहोस्',
                    'disease_watch': 'AI: Cold Stress, Fruit Cracking हेर्नुहोस्'
                },
                'तरकारी': 'काउली, बन्दा',
                'तोरी/तेलहन': 'तोरी रोपाइँ'
            },
            'मंसिर': {  # Nov-Dec (Winter)
                'धान': {
                    'activity': 'धान थन्क्याउने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'राम्रोसँग सुकाउनुहोस्',
                    'disease_watch': 'भण्डारणमा कीराको ध्यान दिनुहोस्'
                },
                'गहुँ': {
                    'activity': 'गहुँ हुर्कने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'आवश्यक भएमा सिँचाई गर्नुहोस्',
                    'disease_watch': 'जाडोमा रोग कम हुन्छ'
                },
                'मकै': {
                    'activity': 'मकै भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'कीराबाट बचाउनुहोस्',
                    'disease_watch': 'AI: Grain Weevil, Storage Mites हेर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु हुर्कने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'जाडोको मौसम राम्रो',
                    'disease_watch': 'AI: जाडोमा रोग कम हुन्छ'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा हुर्कने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'चिसोबाट बचाउनुहोस्',
                    'disease_watch': 'AI: Frost Damage हेर्नुहोस्'
                },
                'तरकारी': 'मुला, गाजर',
                'तोरी/तेलहन': 'तोरी हुर्कने'
            },
            'पुष': {  # Dec-Jan (Peak Winter)
                'धान': {
                    'activity': 'धान भण्डारण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'सुकाएर राम्रो ठाउँमा भण्डारण गर्नुहोस्',
                    'disease_watch': 'भण्डारणमा ढुसी लाग्न सक्छ'
                },
                'गहुँ': {
                    'activity': 'गहुँ सिँचाई',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'आवश्यक भएमा सिँचाई गर्नुहोस्',
                    'disease_watch': 'जाडोमा रोग कम हुन्छ'
                },
                'मकै': {
                    'activity': 'मकै भण्डारण',
                    'ai_disease_risk': 'मध्यम',
                    'care_tips': 'नियमित जाँच गर्नुहोस्',
                    'disease_watch': 'AI: Stored Grain Pests निरीक्षण गर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु हुर्कने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'जाडोमा राम्रो बृद्धि हुन्छ',
                    'disease_watch': 'AI: जाडोमा रोग कम हुन्छ'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल तुड्ने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'चिसोबाट बचाउनुहोस्',
                    'disease_watch': 'AI: Low Temperature Stress'
                },
                'तरकारी': 'साग, फुलगोभी',
                'तोरी/तेलहन': 'तोरी हुर्कने'
            },
            'माघ': {  # Jan-Feb (Late Winter)
                'धान': {
                    'activity': 'धान भण्डारण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'भण्डारणको जाँच गर्नुहोस्',
                    'disease_watch': 'कीराको लागि नियमित निरीक्षण गर्नुहोस्'
                },
                'गहुँ': {
                    'activity': 'गहुँ हुर्कने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'बालीको हेरचाह गर्नुहोस्',
                    'disease_watch': 'जाडोमा रोग कम हुन्छ'
                },
                'मकै': {
                    'activity': 'मकै नर्सरी (पहाडी)',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'बिउ तयारी गर्नुहोस्',
                    'disease_watch': 'AI: स्वस्थ बिउ छान्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु कटाई तयारी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'पाकेको आलुको जाँच गर्नुहोस्',
                    'disease_watch': 'AI: आलु कटाई नजिक आउँदा हेर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा फल तुड्ने',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'नियमित फल तुड्नुहोस्',
                    'disease_watch': 'AI: जाडोमा रोग कम हुन्छ'
                },
                'तरकारी': 'आलु कटाई, नयाँ साग',
                'तोरी/तेलहन': 'तोरी पाक्ने'
            },
            'फाल्गुण': {  # Feb-Mar (Spring Start)
                'धान': {
                    'activity': 'धान भण्डारण',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'अर्को मौसमको तयारी गर्नुहोस्',
                    'disease_watch': 'भण्डारणमा कीराको ध्यान दिनुहोस्'
                },
                'गहुँ': {
                    'activity': 'गहुँ पाक्ने तयारी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'अन्तिम चरणको हेरचाह गर्नुहोस्',
                    'disease_watch': 'फसल कटाई नजिक आउँदा हेर्नुहोस्'
                },
                'मकै': {
                    'activity': 'मकै नर्सरी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'बिउ तयारी र नर्सरी सुरु गर्नुहोस्',
                    'disease_watch': 'AI: स्वस्थ बिउ प्रयोग गर्नुहोस्'
                },
                'आलु': {
                    'activity': 'आलु कटाई',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'पाकेको आलु काट्नुहोस्',
                    'disease_watch': 'AI: कटाई पछि भण्डारण रोग हेर्नुहोस्'
                },
                'गोलभेंडा': {
                    'activity': 'गोलभेंडा नर्सरी',
                    'ai_disease_risk': 'कम',
                    'care_tips': 'नयाँ मौसमको तयारी गर्नुहोस्',
                    'disease_watch': 'AI: स्वस्थ बिउ र नर्सरी तयार गर्नुहोस्'
                },
                'तरकारी': 'काउली',
                'तोरी/तेलहन': 'तोरी कटाई'
            },
            'चैत': {  # Mar-Apr
                'धान': 'नर्सरी तयार',
                'गहुँ': 'गहुँ कटाई',
                'मकै': 'मकै रोपाइँ सुरु',
                'कोदो/फापर': '-',
                'तरकारी': 'साग रोपाइँ',
                'तोरी/तेलहन': '-'
            }
        }
        
        # Traditional calendar structure for cultural context
        self.traditional_calendars = {
            'gurung': {
                'months': [
                    'पौष', 'माघ', 'फागुन', 'चैत', 'बैशाख', 'जेठ',
                    'आषाढ', 'साउन', 'भदौ', 'आश्विन', 'कार्तिक', 'मंसिर'
                ],
                'planting_seasons': {
                    'rice': {'start': 'जेठ', 'end': 'आषाढ', 'advice': 'धान रोप्ने उत्तम समय'},
                    'wheat': {'start': 'कार्तिक', 'end': 'मंसिर', 'advice': 'गहुँ छर्ने समय'},
                    'maize': {'start': 'चैत', 'end': 'बैशाख', 'advice': 'मकै रोप्ने समय'},
                    'millet': {'start': 'जेठ', 'end': 'साउन', 'advice': 'कोदो रोप्ने समय'}
                }
            },
            'magar': {
                'months': [
                    'पुस', 'माघ', 'फागुन', 'चैत', 'बैशाख', 'जेठ',
                    'आषाढ', 'साउन', 'भदौ', 'आश्विन', 'कार्तिक', 'मंसिर'
                ],
                'planting_seasons': {
                    'rice': {'start': 'जेठ', 'end': 'आषाढ', 'advice': 'धान बिजारोपण'},
                    'wheat': {'start': 'कार्तिक', 'end': 'मंसिर', 'advice': 'गहुँ छर्ने'},
                    'barley': {'start': 'कार्तिक', 'end': 'पुस', 'advice': 'जौ छर्ने'},
                    'buckwheat': {'start': 'आषाढ', 'end': 'साउन', 'advice': 'फापर छर्ने'}
                }
            },
            'tharu': {
                'months': [
                    'पौष', 'माघ', 'फागुन', 'चैत', 'बैशाख', 'जेठ',
                    'आषाढ', 'साउन', 'भदौ', 'आश्विन', 'कार्तिक', 'मंसिर'
                ],
                'planting_seasons': {
                    'rice': {'start': 'आषाढ', 'end': 'साउन', 'advice': 'धान रोप्ने मुख्य समय'},
                    'sugarcane': {'start': 'फागुन', 'end': 'चैत', 'advice': 'उखु रोप्ने'},
                    'mustard': {'start': 'कार्तिक', 'end': 'मंसिर', 'advice': 'तोरी छर्ने'}
                }
            }
        }
        
        # Farming wisdom and practices
        self.traditional_practices = {
            'gurung': {
                'monsoon_prep': 'मनसुन अघि खेत तयार गर्नुहोस्',
                'full_moon_planting': 'पूर्णिमामा बीउ छर्दा राम्रो फल्छ',
                'soil_signs': 'माटो गन्ध सुँग्दा रोप्ने समय थाहा हुन्छ'
            },
            'magar': {
                'wind_patterns': 'हावाको दिशा हेरेर काम गर्नुहोस्',
                'bird_migration': 'चराको आवागमन हेरेर मौसम भन्न सकिन्छ',
                'moon_cycles': 'चाँदको फेरबदल अनुसार काम गर्नुहोस्'
            }
        }
    
    def get_current_nepali_month(self) -> str:
        """Get current Nepali month (simplified mapping)"""
        # Simplified mapping - in production, use proper Nepali calendar conversion
        english_month = datetime.now().month
        
        # Rough mapping (April = Baisakh, July = Asar, etc.)
        # Using the same spelling as in the calendar data
        month_mapping = {
            1: 'पुष', 2: 'माघ', 3: 'फाल्गुण', 4: 'चैत',
            5: 'बैशाख', 6: 'जेठ', 7: 'असार', 8: 'साउन',
            9: 'भदौ', 10: 'आश्विन', 11: 'कार्तिक', 12: 'मंसिर'
        }
        
        return month_mapping.get(english_month, 'बैशाख')
    
    def get_seasonal_advice(self, culture: str = 'gurung', crop_type: str = 'rice', 
                           language: str = 'nepali') -> Dict[str, Any]:
        """Get farming advice based on indigenous calendar"""
        try:
            current_month = self.get_current_nepali_month()
            
            advice = {
                'culture': culture,
                'current_month': current_month,
                'crop': crop_type,
                'general_advice': [],
                'planting_advice': {},
                'traditional_wisdom': [],
                'monthly_activities': {}
            }
            
            # Get current month activities from comprehensive calendar
            if current_month in self.crop_calendar:
                monthly_data = self.crop_calendar[current_month]
                advice['monthly_activities'] = monthly_data
                
                # Get specific crop advice for current month
                crop_mapping = {
                    'rice': 'धान',
                    'wheat': 'गहुँ', 
                    'maize': 'मकै',
                    'millet': 'कोदो/फापर',
                    'vegetables': 'तरकारी',
                    'mustard': 'तोरी/तेलहन'
                }
                
                nepali_crop = crop_mapping.get(crop_type, 'धान')
                if nepali_crop in monthly_data:
                    current_activity = monthly_data[nepali_crop]
                    if current_activity != '-':
                        advice['planting_advice'] = {
                            'season': current_month,
                            'description': current_activity,
                            'is_current_season': True
                        }
                
                # Create general advice from all current activities
                general_advice = []
                for crop, activity in monthly_data.items():
                    if activity != '-':
                        general_advice.append(f"{crop}: {activity}")
                advice['general_advice'] = general_advice
            
            # Add traditional wisdom
            if culture in self.traditional_practices:
                wisdom_texts = list(self.traditional_practices[culture].values())
                if language == 'english':
                    wisdom_texts = [self.translate_text(text, language) for text in wisdom_texts]
                advice['traditional_wisdom'] = wisdom_texts
            
            # Add specific recommendations
            advice['recommendations'] = self.get_current_recommendations(
                current_month, crop_type, culture, language
            )
            
            # Translate advice if needed
            if language == 'english':
                advice = self.translate_advice(advice, language)
            
            return advice
        
        except Exception as e:
            return {
                'error': str(e),
                'culture': culture,
                'message': 'पञ्चाङ्ग जानकारी प्राप्त गर्न सकिएन'
            }
    
    def is_planting_season(self, current_month: str, start_month: str, 
                          end_month: str) -> bool:
        """Check if current month is within planting season"""
        months = [
            'पौष', 'माघ', 'फागुन', 'चैत', 'बैशाख', 'जेठ',
            'आषाढ', 'साउन', 'भदौ', 'आश्विन', 'कार्तिक', 'मंसिर'
        ]
        
        try:
            current_idx = months.index(current_month)
            start_idx = months.index(start_month)
            end_idx = months.index(end_month)
            
            if start_idx <= end_idx:
                return start_idx <= current_idx <= end_idx
            else:  # Season crosses year boundary
                return current_idx >= start_idx or current_idx <= end_idx
        
        except ValueError:
            return False
    
    def get_monthly_advice(self, month: str, culture: str) -> List[str]:
        """Get general farming advice for the current month"""
        advice_by_month = {
            'बैशाख': [
                'खेत तयारी गर्ने समय',
                'हलो जोत्ने काम सुरु गर्नुहोस्',
                'बीउ छान्ने र तयार गर्ने'
            ],
            'जेठ': [
                'धान रोप्ने मुख्य समय',
                'पानीको व्यवस्था मिलाउनुहोस्',
                'मकै रोपाइ पूरा गर्नुहोस्'
            ],
            'आषाढ': [
                'मनसुनको तयारी गर्नुहोस्',
                'धान रोपाइ जारी राख्नुहोस्',
                'खेतको पानी निकास सफा गर्नुहोस्'
            ],
            'साउन': [
                'धान हेरचाह र निराई गर्नुहोस्',
                'मल हाल्ने समय',
                'कीरा नियन्त्रण गर्नुहोस्'
            ],
            'भदौ': [
                'बालीको अन्तिम हेरचाह',
                'झार फल्ने बिरुवा सफा गर्नुहोस्',
                'फसल काट्ने तयारी'
            ],
            'आश्विन': [
                'धान काट्ने समय',
                'दशैं तिहारको तयारी',
                'अर्को मौसमको योजना'
            ],
            'कार्तिक': [
                'गहुँ छर्ने समय',
                'खेत तयारी गर्नुहोस्',
                'शीतकालीन बालीको योजना'
            ],
            'मंसिर': [
                'शीतकालीन बाली हेरचाह',
                'तरकारी खेती गर्नुहोस्',
                'बीउ भण्डारण गर्नुहोस्'
            ]
        }
        
        return advice_by_month.get(month, ['सामान्य खेती कार्य जारी राख्नुहोस्'])
    
    def get_auspicious_days(self, month: str, activity: str = 'planting') -> List[str]:
        """Get auspicious days for farming activities (simplified)"""
        # In actual implementation, this would use proper Nepali calendar
        return [
            'पूर्णिमा: बीउ छर्न राम्रो',
            'औंसी: माटो तयार गर्न उत्तम',
            'एकादशी: नयाँ काम सुरु गर्न राम्रो'
        ]
    
    def translate_text(self, text: str, language: str) -> str:
        """Translate text to specified language"""
        if language == 'english' and 'english' in self.translations:
            # Check in different translation categories
            for category in ['advice', 'wisdom', 'months']:
                if text in self.translations['english'][category]:
                    return self.translations['english'][category][text]
        return text  # Return original if no translation found
    
    def translate_advice(self, advice: Dict[str, Any], language: str) -> Dict[str, Any]:
        """Translate advice dictionary to specified language"""
        if language != 'english':
            return advice
        
        translated_advice = advice.copy()
        
        # Translate month names
        if 'current_month' in advice:
            translated_advice['current_month'] = self.translate_text(advice['current_month'], language)
        
        # Translate planting advice
        if 'planting_advice' in advice and 'description' in advice['planting_advice']:
            description = advice['planting_advice']['description']
            translated_advice['planting_advice']['description'] = self.translate_text(description, language)
        
        # Translate general advice
        if 'general_advice' in advice:
            translated_advice['general_advice'] = [
                self.translate_text(item, language) for item in advice['general_advice']
            ]
        
        return translated_advice
    
    def get_current_recommendations(self, month: str, crop: str, culture: str, language: str = 'nepali') -> List[str]:
        """Get specific recommendations based on current month and crop"""
        recommendations = []
        
        # Get recommendations from comprehensive calendar
        if month in self.crop_calendar:
            monthly_data = self.crop_calendar[month]
            
            # Crop-specific recommendations
            crop_mapping = {
                'rice': 'धान',
                'wheat': 'गहुँ', 
                'maize': 'मकै',
                'millet': 'कोदो/फापर',
                'vegetables': 'तरकारी',
                'mustard': 'तोरी/तेलहन'
            }
            
            nepali_crop = crop_mapping.get(crop, 'धान')
            if nepali_crop in monthly_data and monthly_data[nepali_crop] != '-':
                activity = monthly_data[nepali_crop]
                recommendations.append(f"{nepali_crop}: {activity}")
            
            # General monthly recommendations
            active_crops = []
            for crop_name, activity in monthly_data.items():
                if activity != '-':
                    active_crops.append(f"{crop_name}: {activity}")
            
            if active_crops:
                recommendations.extend(active_crops)
        
        # Basic recommendations by crop
        crop_recs = {
            'rice': [
                'धान खेती गर्दा पानीको व्यवस्था राम्रो गर्नुहोस्',
                'कीरा र रोगको निगरानी गर्नुहोस्',
                'उचित मात्रामा मल प्रयोग गर्नुहोस्'
            ],
            'wheat': [
                'गहुँ छर्दा उचित दूरी राख्नुहोस्',
                'सिंचाई आवश्यकता अनुसार गर्नुहोस्',
                'कीरा नियन्त्रणमा ध्यान दिनुहोस्'
            ],
            'maize': [
                'मकै रोप्दा १५-२० सेमी दूरी राख्नुहोस्',
                'घाम र भरपूर पानी चाहिन्छ',
                'काँडा मार्ने काम समयमा गर्नुहोस्'
            ]
        }
        
        if crop in crop_recs:
            recommendations.extend(crop_recs[crop])
        
        # Remove duplicates
        recommendations = list(set(recommendations))
        
        # Translate recommendations if needed
        if language == 'english':
            # Add English translations for common recommendations
            english_recs = {
                'धान खेती गर्दा पानीको व्यवस्था राम्रो गर्नुहोस्': 'Ensure proper water management for rice cultivation',
                'कीरा र रोगको निगरानी गर्नुहोस्': 'Monitor for pests and diseases regularly',
                'उचित मात्रामा मल प्रयोग गर्नुहोस्': 'Apply fertilizers in appropriate quantities',
                'गहुँ छर्दा उचित दूरी राख्नुहोस्': 'Maintain proper spacing while sowing wheat',
                'सिंचाई आवश्यकता अनुसार गर्नुहोस्': 'Irrigate according to crop requirements',
                'कीरा नियन्त्रणमा ध्यान दिनुहोस्': 'Pay attention to pest control measures',
                'मकै रोप्दा १५-२० सेमी दूरी राख्नुहोस्': 'Maintain 15-20 cm spacing while planting maize',
                'घाम र भरपूर पानी चाहिन्छ': 'Requires plenty of sunlight and water',
                'काँडा मार्ने काम समयमा गर्नुहोस्': 'Perform weeding activities timely'
            }
            recommendations = [english_recs.get(rec, rec) for rec in recommendations if rec is not None]
        
        return [rec for rec in recommendations if rec is not None][:10]  # Return top 10, filter out None values

    def get_full_calendar(self, language: str = 'nepali') -> Dict[str, Any]:
        """Get the complete crop calendar for all months"""
        calendar_data = {
            'title': 'नेपाली कृषि पञ्चाङ्ग' if language == 'nepali' else 'Nepali Agricultural Calendar',
            'months': []
        }
        
        month_names = {
            'बैशाख': 'Baisakh (Apr-May)',
            'जेठ': 'Jestha (May-Jun)',
            'असार': 'Ashadh (Jun-Jul)',
            'साउन': 'Shrawan (Jul-Aug)',
            'भदौ': 'Bhadra (Aug-Sep)',
            'आश्विन': 'Ashwin (Sep-Oct)',
            'कार्तिक': 'Kartik (Oct-Nov)',
            'मंसिर': 'Mangsir (Nov-Dec)',
            'पुष': 'Poush (Dec-Jan)',
            'माघ': 'Magh (Jan-Feb)',
            'फाल्गुण': 'Falgun (Feb-Mar)',
            'चैत': 'Chaitra (Mar-Apr)'
        }
        
        for month, activities in self.crop_calendar.items():
            month_data = {
                'month': month,
                'english_name': month_names.get(month, month),
                'activities': activities
            }
            calendar_data['months'].append(month_data)
        
        return calendar_data

    def get_seasonal_summary(self, language: str = 'nepali') -> Dict[str, Any]:
        """Get seasonal summary of agricultural activities"""
        seasons = {
            'बसन्त': {
                'name': 'Spring (बसन्त)',
                'months': ['चैत', 'बैशाख', 'जेठ'],
                'key_activities': [
                    'धान नर्सरी तयारी',
                    'मकै रोपाइँ',
                    'तरकारी रोपाइँ'
                ]
            },
            'गर्मी': {
                'name': 'Summer/Monsoon (गर्मी)',
                'months': ['असार', 'साउन', 'भदौ'],
                'key_activities': [
                    'धान रोपाइँ मुख्य समय',
                    'मकै काँडामार्ने',
                    'तरकारी बन्दा'
                ]
            },
            'शरद': {
                'name': 'Autumn (शरद)',
                'months': ['आश्विन', 'कार्तिक', 'मंसिर'],
                'key_activities': [
                    'धान कटाई',
                    'गहुँ रोपाइँ',
                    'तोरी रोपाइँ'
                ]
            },
            'जाडो': {
                'name': 'Winter (जाडो)',
                'months': ['पुष', 'माघ', 'फाल्गुण'],
                'key_activities': [
                    'गहुँ सिँचाई',
                    'तोरी पाक्ने',
                    'आलु कटाई'
                ]
            }
        }
        
        return seasons
