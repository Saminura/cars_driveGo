import { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { getCars } from '../api/client';
import CarCard from '../components/CarCard';

export default function Home() {
  const [cars, setCars] = useState([]);

  useEffect(() => {
    getCars()
      .then(data => {
        const bmw = data.filter(
          car => car.brand?.toLowerCase() === 'bmw'
        );

        const others = data.filter(
          car => car.brand?.toLowerCase() !== 'bmw'
        );

        setCars([...bmw, ...others].slice(0, 3));
      })
      .catch(error => console.error('Ошибка загрузки:', error));
  }, []);

  return (
    <>
      {/* HERO */}
      <section className="hero">
        <div className="hero-glow" />

        <div className="container hero-content">

          <div className="eyebrow">
            <span /> BMW SIGNATURE COLLECTION
          </div>

          <h1>
            Почувствуй<br />
            характер <em>BMW.</em>
          </h1>

          <p>
            Мощность, элегантность и удовольствие
            от каждой поездки.
            <br />
            Выбирай свой BMW вместе с DRIVEGO.
          </p>

          <div className="hero-actions">
            <Link
              className="btn btn-primary btn-large"
              to="/catalog"
            >
              Выбрать BMW <span>↗</span>
            </Link>

            <a className="text-link" href="#fleet">
              Наша коллекция ↓
            </a>
          </div>

          <div className="hero-stats">
            <div>
              <b>BMW</b>
              <span>премиальный класс</span>
            </div>

            <div>
              <b>24/7</b>
              <span>поддержка</span>
            </div>

            <div>
              <b>100%</b>
              <span>комфорт</span>
            </div>
          </div>
        </div>

        <div className="hero-car">
          <img
            src="https://images.unsplash.com/photo-1555215695-3004980ad54e?w=1800"
            alt="BMW premium collection"
          />

          <div className="hero-car-caption">
            <span>01 / BMW SIGNATURE COLLECTION</span>
            <span>BMW · THE ULTIMATE DRIVING MACHINE</span>
          </div>
        </div>

        <div className="hero-bottom container">
          <span>PREMIUM CAR RENTAL · BISHKEK</span>
          <span>SCROLL TO EXPLORE ↓</span>
        </div>
      </section>

      {/* BMW COLLECTION */}
      <section className="section" id="fleet">
        <div className="container">

          <div className="section-heading">
            <div>
              <div className="eyebrow">
                BMW COLLECTION
              </div>

              <h2>
                Найди свой <em>BMW.</em>
              </h2>

              <p>
                От спортивной динамики до абсолютного комфорта.
              </p>
            </div>

            <Link className="btn btn-outline" to="/catalog">
              Все автомобили ↗
            </Link>
          </div>

          <div className="car-grid">
            {cars.length > 0 ? (
              cars.map(car => (
                <CarCard key={car.id} car={car} />
              ))
            ) : (
              <p className="muted">
                Загружаем коллекцию автомобилей...
              </p>
            )}
          </div>

        </div>
      </section>

      {/* ABOUT */}
      <section className="section about-section" id="about">
        <div className="container about-grid">

          <div>
            <div className="eyebrow">
              THE DRIVEGO EXPERIENCE
            </div>

            <h2>
              Почувствуй<br />
              <em>удовольствие.</em>
            </h2>
          </div>

          <div>
            <p className="about-copy">
              DRIVEGO — премиальный сервис аренды автомобилей.
              Мы объединяем качество, комфорт и свободу движения.
              Выбирай автомобиль, который отражает твой характер.
            </p>

            <div className="feature-list">

              <div>
                <b>01</b>
                <span>
                  <strong>Премиальный автопарк</strong>
                  <small>
                    Подбор автомобилей для разных целей и поездок.
                  </small>
                </span>
              </div>

              <div>
                <b>02</b>
                <span>
                  <strong>Простое бронирование</strong>
                  <small>
                    Оставь заявку всего за несколько минут.
                  </small>
                </span>
              </div>

              <div>
                <b>03</b>
                <span>
                  <strong>Комфорт и безопасность</strong>
                  <small>
                    Забота о клиентах на каждом этапе аренды.
                  </small>
                </span>
              </div>

            </div>
          </div>
        </div>
      </section>

      {/* CTA */}
      <section className="cta-band">
        <div className="container cta-inner">

          <div>
            <div className="eyebrow">
              YOUR NEXT JOURNEY STARTS HERE
            </div>

            <h2>
              Твой следующий BMW ждёт тебя.
            </h2>
          </div>

          <Link
            className="btn btn-primary btn-large"
            to="/catalog"
          >
            Выбрать автомобиль ↗
          </Link>

        </div>
      </section>
    </>
  );
}