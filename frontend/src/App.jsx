import { Routes,Route } from 'react-router-dom';
import Navbar from './components/Navbar';import Footer from './components/Footer';
import Home from './pages/Home';import Catalog from './pages/Catalog';import CarDetail from './pages/CarDetail';import Booking from './pages/Booking';
export default function App(){return <><Navbar/><Routes><Route path="/" element={<Home/>}/><Route path="/catalog" element={<Catalog/>}/><Route path="/cars/:id" element={<CarDetail/>}/><Route path="/booking" element={<Booking/>}/><Route path="*" element={<main className="page-shell container"><h1>Страница не найдена</h1></main>}/></Routes><Footer/></>}
