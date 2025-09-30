Spree::Core::Engine.routes.draw do
  namespace :admin domatch '/pop_up_manager' => 'pop_up_manager#index'end
end
