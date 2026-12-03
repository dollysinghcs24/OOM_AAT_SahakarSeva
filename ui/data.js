// Demo data for the SahakarSeva prototype. Names and societies are sample data.
const SERVICES = [
  { id: "ELECTRICIAN", name: "Electrician", kn: "ಎಲೆಕ್ಟ್ರಿಷಿಯನ್", rate: 260, note: "Wiring, fan, switchboard", icon: "bolt" },
  { id: "PLUMBER", name: "Plumber", kn: "ಪ್ಲಂಬರ್", rate: 240, note: "Leaks, taps, tank cleaning", icon: "drop" },
  { id: "CARPENTER", name: "Carpenter", kn: "ಬಡಗಿ", rate: 280, note: "Doors, furniture repair", icon: "saw" },
  { id: "PAINTER", name: "Painter", kn: "ಬಣ್ಣಗಾರ", rate: 220, note: "Touch-ups, full rooms", icon: "brush" },
  { id: "DOMESTIC_HELP", name: "Domestic help", kn: "ಮನೆ ಕೆಲಸ", rate: 160, note: "Cleaning, cooking", icon: "home" },
  { id: "CAREGIVER", name: "Caregiver", kn: "ಆರೈಕೆದಾರ", rate: 200, note: "Elderly and patient care", icon: "heart" },
  { id: "DRIVER", name: "Driver", kn: "ಚಾಲಕ", rate: 210, note: "Hourly or outstation", icon: "wheel" },
  { id: "GARDENER", name: "Gardener", kn: "ತೋಟಗಾರ", rate: 170, note: "Lawns, terrace gardens", icon: "leaf" },
];

const SOCIETIES = {
  BLC: { name: "Basavanagudi Labour Cooperative Society", reg: "KA/LCS/BNG/0412", members: 64 },
  JLC: { name: "Jayanagar Labour Cooperative Society", reg: "KA/LCS/BNG/0377", members: 48 },
};

const WORKERS = [
  { id: "W-1093", name: "Manjunath R.", service: "PLUMBER", society: "BLC", rating: 4.8, jobs: 312, km: 1.4, cert: "NSQF L4 Plumbing · NSDC", since: 2019, lang: "Kannada, Hindi" },
  { id: "W-1120", name: "Shabana Begum", service: "ELECTRICIAN", society: "JLC", rating: 4.7, jobs: 208, km: 2.2, cert: "ITI Electrician · DGT", since: 2021, lang: "Urdu, Kannada" },
  { id: "W-1176", name: "Ravi Kumar S.", service: "PLUMBER", society: "BLC", rating: 4.5, jobs: 141, km: 3.1, cert: "NSQF L3 Plumbing · NSDC", since: 2022, lang: "Kannada, Tamil" },
];

const SLOTS = ["Today 4:00 pm", "Today 6:00 pm", "Tomorrow 9:00 am", "Tomorrow 11:30 am", "Tomorrow 2:00 pm"];

const PENDING_VERIFICATION = [
  { name: "Lakshmi Devi", service: "Caregiver", doc: "GDA certificate", submitted: "2 h ago" },
  { name: "Imran Pasha", service: "Electrician", doc: "ITI marksheet", submitted: "5 h ago" },
  { name: "Gowramma K.", service: "Domestic help", doc: "Aadhaar + police NOC", submitted: "yesterday" },
];

const ESCALATIONS = [
  { id: "SS-24117", service: "Caregiver", area: "Banashankari", wait: "9 min", reason: "3 offers declined" },
  { id: "SS-24121", service: "Carpenter", area: "Kathriguppe", wait: "6 min", reason: "no worker in 5 km" },
];

const BOOKINGS = [
  { id: "SS-24102", customer: "Meera Rao", service: "Plumber", worker: "Manjunath R.", status: "IN_SERVICE", amount: 540 },
  { id: "SS-24105", customer: "Sri Krishna PG", service: "Domestic help", worker: "Gowramma K.", status: "ASSIGNED", amount: 480 },
  { id: "SS-24109", customer: "Anil Hegde", service: "Electrician", worker: "Shabana Begum", status: "AWAITING_PAYMENT", amount: 690 },
  { id: "SS-24111", customer: "Vidya Shetty", service: "Painter", worker: "Ramesh N.", status: "CLOSED", amount: 2860 },
  { id: "SS-24113", customer: "Prakash M.", service: "Driver", worker: "Suresh B.", status: "DISPUTED", amount: 1050 },
];

// demand forecast for next 7 days (bookings expected per service, from the federation model)
const DEMAND = [
  { s: "Domestic help", now: 46, next: 58 },
  { s: "Plumber", now: 31, next: 37 },
  { s: "Electrician", now: 28, next: 35 },
  { s: "Caregiver", now: 19, next: 27 },
  { s: "Painter", now: 12, next: 9 },
  { s: "Carpenter", now: 10, next: 11 },
];
